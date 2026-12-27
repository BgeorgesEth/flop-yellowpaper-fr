#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Préparer des tâches « un canal = un chapitre » : le texte anglais est donné UNE fois, puis traduit passage par passage.

Question 1 : règles, glossaire filtré, passages français déjà relus qui précèdent, chapitre anglais, « traduis le
passage 1 ». Questions suivantes : « traduis le passage k », sans recopier le texte. Puis une relecture (chaque
passage est relu une seule fois) et une correction des seuls blocs fautifs.

Rien n'est acheté ni déposé : les fiches vont dans le dossier de SORTIE donné, jamais dans la file réelle. Le format
n'est pas encore branché dans l'agent (reprise d'un chapitre incomplet : voir la clé « contexte_de »).

    python3 outils/preparer-chapitre.py 46 48 --sortie /tmp/chapitre --apercu
    python3 outils/preparer-chapitre.py 46 48 --apercu                      # aperçu seul, rien n'est écrit
    python3 outils/preparer-chapitre.py --recomposer DOSSIER --sortie /tmp/recu   # réponses → un fichier par morceau
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import math
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent

# Mêmes valeurs que agent-flop : taches.py (SEPARATEUR, CONSIGNE_MAX, GROUPE_MAX) et devnet/acheter.mjs.
SEPARATEUR = "\n\n===== QUESTION SUIVANTE =====\n\n"
SEPARATEUR_REPONSES = "\n\n===== RÉPONSE SUIVANTE =====\n\n"
CONSIGNE_MAX, QUESTIONS_MAX, CONTEXTE_MAX = 70_000, 20, 38_000
# agent.py n'applique « max_jetons » que s'il est PLUS PETIT que le réglage général (1 536 par défaut dans
# testnet_reel.py) : une réponse plus longue serait coupée. La taille des passages en découle.
JETONS_REPONSE = 1536

CAR_CONTROLE = 3.0      # le calcul d'acheter.mjs : un jeton pour trois caractères (large, pour refuser à temps)
CAR_GN = 3.5            # pour estimer le Gn sans le gonfler ; HYPOTHÈSE, à recaler sur le relevé « tours » du script
RATIO_FR, RATIO_FR_MAX = 1.26, 1.44      # français / anglais, médiane et maximum des morceaux déjà traduits (23/12/2026)
PRECEDENT_MAX = 4000    # caractères de français déjà relu, juste avant le chapitre
RELECTURE_CAR = 1200    # longueur attendue d'une relecture

REPERE = re.compile(r"^[ \t*]*\[\[(\d{3}(?:-\d+)?)\]\][ \t*]*$", re.M)
FIN_TRADUCTION, FIN_CORRECTION, FIN_CONTROLE = "FIN-DE-TRADUCTION", "FIN-DE-CORRECTION", "FIN-DE-CONTROLE"
CONTROLE_PASSAGES = 4   # passages par tableau de contrôle : au-delà, le tableau ne tient plus dans une réponse


class Refus(Exception):
    """Le chapitre demandé ne doit pas être préparé ; le message dit pourquoi."""


def outil(nom: str):
    spec = importlib.util.spec_from_file_location(nom.replace("-", "_"), Path(__file__).with_name(nom + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def gn(jetons: float) -> float:
    """Gn d'un tour en qwen3-14b, pour ses jetons d'entrée et de sortie."""
    return 29.54 * jetons + 0.0004096 * jetons ** 2


def passage_max(jetons_reponse: int) -> int:
    """Caractères d'anglais dont la traduction tient dans la réponse, comptée large."""
    return int((jetons_reponse - 40) * CAR_CONTROLE / 1.30)


# --- découpe -----------------------------------------------------------------------------------------------------

def blocs_du_morceau(numero: int, texte: str, maxi: int) -> list[dict]:
    """Un morceau entier s'il tient dans un passage, sinon coupé par parties.py (recollable)."""
    if REPERE.search(texte) or SEPARATEUR.strip() in texte or SEPARATEUR_REPONSES.strip() in texte:
        raise Refus(f"morceau {numero:03d} : le texte contient une ligne qui ressemble à nos repères")
    # parties.py rattache un bout de moins de 250 caractères à son voisin, quitte à dépasser : on lui en garde la place.
    parties = (outil("parties").couper(texte, maxi - 260) if len(texte) > maxi
               else [{"texte": texte, "jonction": "\n\n", "entete": False}])
    plusieurs = len(parties) > 1
    return [{"nom": f"{numero:03d}-{i + 1}" if plusieurs else f"{numero:03d}", "morceau": numero, **p}
            for i, p in enumerate(parties)]


def en_passages(blocs: list[dict], maxi: int) -> list[list[dict]]:
    """Des blocs consécutifs, regroupés tant que le passage tient dans une réponse."""
    passages: list[list[dict]] = []
    for bloc in blocs:
        if len(bloc["texte"]) > maxi:
            raise Refus(f"bloc {bloc['nom']} : {len(bloc['texte'])} caractères insécables, plus que les {maxi} "
                        "d'une réponse ; garde ce morceau pour l'ancien format")
        if passages and sum(len(b["texte"]) + 12 for b in passages[-1]) + len(bloc["texte"]) + 12 <= maxi:
            passages[-1].append(bloc)
        else:
            passages.append([bloc])
    return passages


# --- questions ---------------------------------------------------------------------------------------------------

def noms(passage: list[dict]) -> str:
    return ", ".join(f"[[{b['nom']}]]" for b in passage)


def demander(k: int, passage: list[dict]) -> str:
    return (f"Traduis maintenant en français le passage {k} ({noms(passage)}), et lui seul, selon les règles. Recopie telle "
            f"quelle, seule sur sa ligne, chaque ligne de repère entre doubles crochets, suivie de la traduction de son "
            f"bloc. Termine par une ligne {FIN_TRADUCTION} puis arrête-toi.")


def contexte_commun(passages: list[list[dict]], precedent: str) -> str:
    preparer = outil("preparer-tache")
    regles = preparer.REGLES.split("Règles :\n", 1)[1].split("{glossaire}", 1)[0].strip()
    source = "\n\n".join(f"=== PASSAGE {k} ===\n" + "\n\n".join(f"[[{b['nom']}]]\n{b['texte']}" for b in p)
                         for k, p in enumerate(passages, 1))
    tout = "\n".join(b["texte"] for p in passages for b in p)
    avant = (f"\nTraduction française déjà validée du texte qui précède immédiatement (pour le ton et les termes ; "
             f"ne la retraduis pas) :\n----------\n{precedent}\n----------\n") if precedent else ""
    return (f"Tu es traducteur technique. Voici un extrait suivi de la spécification du protocole FLOP (un réseau "
            f"d'inférence d'IA), découpé en {len(passages)} passages. Je te demanderai de les traduire en français un par "
            f"un, puis de contrôler ta traduction élément par élément et de la corriger. Le texte anglais ne sera pas répété.\n\n"
            f"Règles de traduction, valables pour tous les passages :\n{regles}\n{preparer.termes(tout)}{avant}\n"
            f"Texte anglais :\n----------\n{source}\n----------\n")


def relire(premier: int, dernier: int) -> str:
    """24/12/2026 : un tableau de contrôle, élément par élément. L'ancienne relecture libre (« cherche les erreurs »)
    revenait toujours « AUCUNE ERREUR TROUVÉE » en deux secondes : le modèle ne relisait pas. Ici il doit citer
    chaque élément des deux textes, ce qui se vérifie à la main ou avec verifier-traduction.py."""
    quoi = f"du passage {premier}" if premier == dernier else f"des passages {premier} à {dernier}"
    return (f"Dresse le tableau de contrôle {quoi}. Parcours le texte anglais dans l'ordre et relève CHAQUE élément de "
            "ces deux sortes : (a) un mot normatif (MUST, MUST NOT, SHALL, SHOULD, SHOULD NOT, MAY, REQUIRED…) ; (b) un "
            "nombre avec son unité, un seuil, un pourcentage ou un renvoi de section. Une ligne par élément, sous cette "
            "forme exacte :\nrepère du bloc | mots anglais (trois à huit mots, recopiés) | mots de ta traduction "
            "(recopiés) | OK ou ÉCART\nÉCART si le sens normatif, le nombre, l'unité ou le renvoi diffère, ou si "
            "l'élément manque dans ta traduction (écris alors ABSENT). N'omets aucun élément, même conforme ; pas de "
            f"phrase d'introduction ni de commentaire. Termine par une ligne {FIN_CONTROLE} puis arrête-toi.")


def corriger() -> str:
    return ("Récris uniquement les blocs où tes tableaux de contrôle portent une ligne ÉCART, en corrigeant ces écarts et "
            "sans rien changer d'autre. Pour chacun : sa ligne de repère entre doubles crochets, puis sa traduction complète corrigée. "
            "Commence par le bloc dont l'erreur change le plus le sens. Ne récris aucun bloc sans écart. Termine par une "
            f"ligne {FIN_CORRECTION}. Si aucun tableau ne porte d'ÉCART, écris seulement : AUCUNE CORRECTION NÉCESSAIRE.")


def construire(textes: dict[int, str], precedent: str = "", jetons_reponse: int = JETONS_REPONSE) -> list[dict]:
    """Les fiches du chapitre, dans l'ordre des questions. `textes` : numéro de morceau → anglais."""
    numeros = sorted(textes)
    if not numeros or numeros != list(range(numeros[0], numeros[-1] + 1)):
        raise Refus("les morceaux d'un chapitre doivent se suivre")
    maxi = passage_max(jetons_reponse)
    passages = en_passages([b for n in numeros for b in blocs_du_morceau(n, textes[n].strip(), maxi)], maxi)
    n = len(passages)
    # Chaque passage est contrôlé une seule fois, par tranches égales de CONTROLE_PASSAGES passages au plus.
    tranches = math.ceil(n / CONTROLE_PASSAGES)
    bornes = [round(i * n / tranches) for i in range(tranches + 1)]
    moities = [(bornes[i] + 1, bornes[i + 1]) for i in range(tranches)]
    if n + len(moities) + 1 > QUESTIONS_MAX:
        raise Refus(f"{n} passages, soit {n + len(moities) + 1} questions : un canal en pose {QUESTIONS_MAX} au plus. "
                    "Réduis la plage de morceaux")
    contexte = contexte_commun(passages, precedent)
    questions = [{"role": "traduction", "passage": k, "consigne": demander(k, p),
                  "blocs": [{c: b[c] for c in ("nom", "morceau", "jonction", "entete")} for b in p],
                  "car_en": sum(len(b["texte"]) for b in p)} for k, p in enumerate(passages, 1)]
    questions += [{"role": "controle", "passages": [a, b], "consigne": relire(a, b)} for a, b in moities]
    questions.append({"role": "correction", "consigne": corriger()})
    questions[0]["consigne"] = contexte + "\n" + questions[0]["consigne"]

    chapitre = f"chap-{numeros[0]:03d}-{numeros[-1]:03d}"
    fiches = []
    for i, q in enumerate(questions, 1):
        fiche = {"usage": f"traduction française de la spécification FLOP, morceaux {numeros[0]:03d} à {numeros[-1]:03d}, "
                          f"question {i} sur {len(questions)} ({q['role']})",
                 # Texte et non nombre : taches.py groupe sur la présence de la clé, recevoir-tout.py ignore ce qui
                 # n'est pas un numéro.
                 "morceau": chapitre, "chapitre": chapitre, "question": i, "questions": len(questions),
                 "sequestre_max": "1.5", "max_jetons": jetons_reponse, **q}
        fiche.update({"contexte": contexte} if i == 1 else {"contexte_de": f"{chapitre}-q01"})
        fiches.append({"nom": f"{chapitre}-q{i:02d}", "fiche": fiche})
    controler(fiches)
    return fiches


# --- budget ------------------------------------------------------------------------------------------------------

def budget(fiches: list[dict]) -> list[dict]:
    """Par question : caractères posés, contexte selon le calcul d'acheter.mjs (pire cas), jetons et Gn probables."""
    lignes, large, probable, cumul = [], 0.0, 0.0, 0.0
    for f in fiches:
        d = f["fiche"]
        question, plafond = len(d["consigne"]), d["max_jetons"]
        if d["role"] == "traduction":
            reponse, pire = d["car_en"] * RATIO_FR, d["car_en"] * RATIO_FR_MAX
        else:                                   # au pire, une réponse qui va jusqu'à sa limite
            # un tableau de contrôle : une réponse aux deux tiers de sa limite ; l'ancienne relecture : 1 200 caractères
            reponse = {"relecture": RELECTURE_CAR, "controle": plafond * CAR_GN * 2 / 3}.get(d["role"], plafond * CAR_GN / 2)
            pire = plafond * CAR_GN
        controle = math.ceil((large + question) / CAR_CONTROLE) + plafond
        jetons = (probable + question + reponse) / CAR_GN
        cumul += gn(jetons)
        lignes.append({"nom": f["nom"], "role": d["role"], "caracteres": question, "controle": controle,
                       "jetons": round(jetons), "reponse": round(reponse / CAR_GN), "gn": gn(jetons), "cumul": cumul})
        large, probable = large + question + pire, probable + question + reponse
    return lignes


def controler(fiches: list[dict]) -> None:
    total = len(SEPARATEUR.join(f["fiche"]["consigne"] for f in fiches))
    if total > CONSIGNE_MAX:
        raise Refus(f"questions réunies : {total} caractères, plus que les {CONSIGNE_MAX} de taches.py")
    pire = max(l["controle"] for l in budget(fiches))
    if pire > CONTEXTE_MAX:
        raise Refus(f"contexte final estimé à {pire} jetons au pire, plus que la limite de {CONTEXTE_MAX}. "
                    "Réduis la plage de morceaux")


def apercu(fiches: list[dict]) -> str:
    def n(x: float) -> str:
        return f"{round(x):,}".replace(",", " ")
    lignes = budget(fiches)
    sortie = [f"{'question':<18}{'rôle':<12}{'car. posés':>11}{'contrôle':>10}{'jetons tour':>13}{'dont rép.':>11}{'Gn tour':>12}{'Gn cumulé':>13}"]
    for l in lignes:
        sortie.append(f"{l['nom']:<18}{l['role']:<12}{n(l['caracteres']):>11}{n(l['controle']):>10}{n(l['jetons']):>13}"
                      f"{n(l['reponse']):>11}{n(l['gn']):>12}{n(l['cumul']):>13}")
    d = fiches[0]["fiche"]
    sortie.append(f"Total prévu : {n(lignes[-1]['cumul'])} Gn en {len(fiches)} questions ; contexte au pire "
                  f"{n(max(l['controle'] for l in lignes))} jetons sur {n(CONTEXTE_MAX)} ; anglais à traduire "
                  f"{n(sum(f['fiche'].get('car_en', 0) for f in fiches))} caractères ; contexte commun {n(len(d['contexte']))} caractères.")
    sortie.append(f"« contrôle » : calcul d'acheter.mjs, réponses au plus long. « jetons tour » et Gn : estimation à {CAR_GN} "
                  "caractères par jeton, réponses de longueur ordinaire, sans réflexion cachée du modèle.")
    return "\n".join(sortie)


# --- lecture du dépôt --------------------------------------------------------------------------------------------

def precedent_relu(premier: int, etats: dict[int, dict]) -> tuple[str, list[int]]:
    """Le français RELU qui touche le chapitre : on remonte tant que les morceaux se suivent, sans trou."""
    pris: list[int] = []
    longueur, n = 0, premier - 1
    while n in etats and etats[n]["etat"] == "relu" and longueur + len(etats[n]["fr"].strip()) <= PRECEDENT_MAX:
        pris.insert(0, n)
        longueur += len(etats[n]["fr"].strip())
        n -= 1
    return "\n\n".join(etats[i]["fr"].strip() for i in pris), pris


def verifier_plage(numeros: list[int], etats: dict[int, dict], file: Path | None) -> None:
    """Jamais deux fois le même travail : ni ce qui est rangé, ni ce qui est déjà acheté."""
    absents = [n for n in numeros if n not in etats]
    if absents:
        raise Refus("morceau(x) introuvable(s) : " + ", ".join(f"{n:03d}" for n in absents))
    faits = [n for n in numeros if etats[n]["fr"] is not None or etats[n]["a_un_premier_jet"]]
    if faits:
        raise Refus("déjà traduit(s), à ne pas racheter : " + ", ".join(f"{n:03d}" for n in faits))
    if file is not None:
        achetes = sorted({f.name.removesuffix(".reponse.txt") for n in numeros for f in file.glob(f"yp-{n:03d}*.reponse.txt")})
        if achetes:
            raise Refus("réponse(s) déjà achetée(s) : " + ", ".join(achetes))


def verifier_sortie(dossier: Path) -> Path:
    dossier = dossier.expanduser().resolve()
    if "Technocore-preuves" in dossier.parts:
        raise Refus("ce dossier est la file réelle de l'agent : cet outil n'y écrit jamais")
    return dossier


# --- retour des réponses -----------------------------------------------------------------------------------------

def decouper_reponse(texte: str, attendus: list[str], fin: str) -> tuple[dict[str, str], bool]:
    """Les blocs d'une réponse, par repère, et si elle est complète (sa marque de fin est là). Le dernier bloc d'une
    réponse coupée est écarté : il lui manque sa fin."""
    texte = re.sub(r"(?s)<think>.*?</think>", "", texte)
    marque = re.search(rf"^[ \t*]*{fin}[ \t*]*$", texte, re.M)
    complete = marque is not None
    if marque:
        texte = texte[:marque.start()]
    morceaux = REPERE.split(texte)
    trouves: dict[str, str] = {}
    ordre: list[str] = []
    for nom, corps in zip(morceaux[1::2], morceaux[2::2]):
        if nom in attendus and nom not in trouves and corps.strip():
            trouves[nom] = corps.strip()
            ordre.append(nom)
    if not ordre and len(attendus) == 1 and fin == FIN_TRADUCTION and len(morceaux) == 1 and texte.strip():
        trouves[attendus[0]], ordre = texte.strip(), [attendus[0]]      # un seul bloc attendu : le repère oublié est sans conséquence
    if not complete and ordre:
        del trouves[ordre[-1]]
    return trouves, complete


def recomposer(dossier: Path, sortie: Path) -> list[str]:
    """Écrit NNN.md (premier jet) et, si la correction l'a touché, NNN.corrige.md. Rien n'est choisi à la place du
    relecteur : les écarts mécaniques des deux versions sont affichés côte à côte."""
    decoupe, verif = outil("parties"), outil("verifier-traduction")
    messages: list[str] = []
    chapitres: dict[str, list[tuple[Path, dict]]] = {}
    for f in sorted(dossier.glob("chap-*-q*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        chapitres.setdefault(d["chapitre"], []).append((f, d))
    sortie.mkdir(parents=True, exist_ok=True)
    for chapitre, fiches in chapitres.items():
        blocs, jets, corriges = [], {}, {}
        for f, d in fiches:
            reponse = f.with_name(f.stem + ".reponse.txt")
            blocs += d.get("blocs", [])
            if d["role"] in ("relecture", "controle"):
                continue
            if not reponse.is_file():
                messages.append(f"{f.stem} : pas de réponse")
                continue
            texte = reponse.read_text(encoding="utf-8")
            if d["role"] == "traduction":
                attendus = [b["nom"] for b in d["blocs"]]
                trouves, complete = decouper_reponse(texte, attendus, FIN_TRADUCTION)
                jets.update(trouves)
                manque = [a for a in attendus if a not in trouves]
                if manque or not complete:
                    messages.append(f"{f.stem} : " + ("" if complete else "réponse coupée ou sans marque de fin ; ")
                                    + "bloc(s) à reprendre : " + (", ".join(manque) or "aucun"))
            else:
                corriges = decouper_reponse(texte, [b["nom"] for b in blocs], FIN_CORRECTION)[0]
        for numero in sorted({b["morceau"] for b in blocs}):
            siens = [b for b in blocs if b["morceau"] == numero]
            if any(b["nom"] not in jets for b in siens):
                messages.append(f"morceau {numero:03d} : incomplet, pas écrit")
                continue
            anglais = (RACINE / "morceaux" / "en" / f"{numero:03d}.md").read_text(encoding="utf-8")
            jet = decoupe.recoller([jets[b["nom"]] for b in siens], siens)
            (sortie / f"{numero:03d}.md").write_text(jet, encoding="utf-8")
            bilan = f"morceau {numero:03d} : {len(verif.comparer(f'{numero:03d}', anglais, jet))} écart(s) mécanique(s)"
            if any(b["nom"] in corriges for b in siens):
                corrige = decoupe.recoller([corriges.get(b["nom"], jets[b["nom"]]) for b in siens], siens)
                (sortie / f"{numero:03d}.corrige.md").write_text(corrige, encoding="utf-8")
                bilan += f", {len(verif.comparer(f'{numero:03d}', anglais, corrige))} après correction (à comparer à la main)"
            messages.append(bilan)
    return messages


# --- ligne de commande -------------------------------------------------------------------------------------------

def principal(arguments: list[str]) -> int:
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("premier", type=int, nargs="?")
    a.add_argument("dernier", type=int, nargs="?")
    a.add_argument("--sortie", type=Path, help="dossier où écrire (jamais la file réelle)")
    a.add_argument("--apercu", action="store_true", help="imprimer le budget de chaque question")
    a.add_argument("--file", type=Path, help="file de tâches à consulter (noms de fichiers seulement) pour ne rien racheter")
    a.add_argument("--jetons-reponse", type=int, default=JETONS_REPONSE, help="longueur maximale d'une réponse (réglage de l'agent)")
    a.add_argument("--recomposer", type=Path, metavar="DOSSIER", help="recoller les réponses reçues, un fichier par morceau")
    o = a.parse_args(arguments)
    try:
        sortie = verifier_sortie(o.sortie) if o.sortie else None
        if o.recomposer:
            if sortie is None or sortie.is_relative_to(RACINE / "morceaux"):
                raise Refus("--recomposer demande un dossier --sortie hors de morceaux/")
            print("\n".join(recomposer(o.recomposer, sortie)) or "aucune fiche de chapitre dans ce dossier")
            return 0
        if o.premier is None or not (sortie or o.apercu):
            a.error("donne une plage de morceaux, et --sortie DOSSIER ou --apercu")
        numeros = list(range(o.premier, (o.dernier if o.dernier is not None else o.premier) + 1))
        etats = {m["numero"]: m for m in outil("avancement").morceaux()}
        verifier_plage(numeros, etats, o.file)
        textes = {n: (RACINE / "morceaux" / "en" / f"{n:03d}.md").read_text(encoding="utf-8") for n in numeros}
        precedent, pris = precedent_relu(numeros[0], etats)
        fiches = construire(textes, precedent, o.jetons_reponse)
    except Refus as raison:
        print(f"REFUSÉ : {raison}.", file=sys.stderr)
        return 1
    print("Français relu qui précède : " + (", ".join(f"{n:03d}" for n in pris) or
          f"aucun (le morceau {numeros[0] - 1:03d} n'est pas relu)"))
    titres = [t for n in numeros for t in re.findall(r"(?m)^## .+$", textes[n])]
    if len(titres) > 1 or (titres and not textes[numeros[0]].lstrip().startswith("## ")):
        print("ATTENTION : la plage déborde sur un autre chapitre (" + " ; ".join(titres) + "). Un texte sans lien avec les "
              "passages à traduire n'a rien à faire dans le contexte.")
    if o.apercu:
        print(apercu(fiches))
    if sortie:
        sortie.mkdir(parents=True, exist_ok=True)
        existants = [f["nom"] for f in fiches if (sortie / f"{f['nom']}.json").exists()]
        if existants:
            print(f"REFUSÉ : {', '.join(existants)} existe(nt) déjà dans {sortie}.", file=sys.stderr)
            return 1
        for f in fiches:
            (sortie / f"{f['nom']}.json").write_text(json.dumps(f["fiche"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{len(fiches)} fiches écrites dans {sortie}. Rien n'est déposé ni acheté.")
    return 0


if __name__ == "__main__":
    raise SystemExit(principal(sys.argv[1:]))
