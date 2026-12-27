#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Préparer des tâches de lecture de la spécification FLOP, au format « un canal = un extrait » de preparer-chapitre.py :
le texte anglais est donné UNE fois, puis une question par morceau.

Deux genres (24/12/2026, demande de l'utilisateur) :
  glossaire : pour chaque morceau, ses termes techniques (anglais, français, définition, repère) ; puis l'index.
  resume    : un « en bref » de l'extrait ; pour chaque morceau, un résumé et deux questions-réponses ; puis les
              points à retenir.

Un chapitre de la spécification trop long pour un canal est coupé en tranches de TRANCHE_MAX morceaux au plus.
Rien n'est acheté ni déposé : les fiches vont dans le dossier --sortie, jamais dans la file réelle.

    python3 outils/preparer-lecture.py --plan                               # chapitres, tranches, estimation
    python3 outils/preparer-lecture.py glossaire 51 57 --apercu
    python3 outils/preparer-lecture.py resume 51 57 --sortie /tmp/lecture
    python3 outils/preparer-lecture.py tout --sortie DOSSIER                # toutes les tranches saines, les deux genres
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
TRANCHE_MAX = 12        # morceaux par canal : 13 à 14 questions, ce qu'un canal de 20 minutes laisse poser
JETONS_REPONSE = 600
# Morceaux dont la copie anglaise locale a perdu du texte (relevé du 23/12/2026) : rien n'est préparé dessus tant que
# la copie n'est pas refigée. Vider cette liste une fois la copie réparée.
ABIMES = {63, 100, 101, 126, 128, 132, 136, 137, 142}
GENRES = {"glossaire": "zg", "resume": "zr"}     # préfixes rangés APRÈS « chap- » et « yp- » : la traduction passe d'abord


def outil(nom: str):
    spec = importlib.util.spec_from_file_location(nom.replace("-", "_"), Path(__file__).with_name(nom + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


c = outil("preparer-chapitre")


def lire_morceaux() -> dict[int, str]:
    return {int(f.stem): f.read_text(encoding="utf-8").strip() for f in sorted((RACINE / "morceaux" / "en").glob("[0-9][0-9][0-9].md"))}


def chapitres(textes: dict[int, str]) -> list[dict]:
    """Les chapitres de la spécification : chacun commence au morceau qui porte son titre « ## »."""
    sortie: list[dict] = []
    for n in sorted(textes):
        titre = re.search(r"(?m)^## (.+)$", textes[n])
        if titre or not sortie:
            sortie.append({"titre": titre.group(1).strip() if titre else "Préambule", "morceaux": []})
        sortie[-1]["morceaux"].append(n)
    return sortie


def tranches(textes: dict[int, str]) -> list[dict]:
    """Chaque chapitre, coupé en parts égales de TRANCHE_MAX morceaux au plus."""
    sortie = []
    for ch in chapitres(textes):
        m = ch["morceaux"]
        parts = -(-len(m) // TRANCHE_MAX)
        taille = -(-len(m) // parts)
        for i in range(parts):
            lot = m[i * taille:(i + 1) * taille]
            if lot:
                sortie.append({"titre": ch["titre"], "part": i + 1, "parts": parts, "morceaux": lot,
                               "abimes": sorted(ABIMES & set(lot))})
    return sortie


def contexte(numeros: list[int], textes: dict[int, str], titre: str, genre: str) -> str:
    source = "\n\n".join(f"[[{n:03d}]]\n{textes[n]}" for n in numeros)
    for n in numeros:
        if c.REPERE.search(textes[n]) or c.SEPARATEUR.strip() in textes[n]:
            raise c.Refus(f"morceau {n:03d} : le texte contient une ligne qui ressemble à nos repères")
    termes = outil("preparer-tache").termes(source)
    but = ("d'en dresser le glossaire français, morceau par morceau, puis l'index" if genre == "glossaire" else
           "d'en écrire un résumé français pour un lecteur débutant, morceau par morceau, avec des questions-réponses")
    return (f"Voici un extrait de la spécification du protocole FLOP (un réseau d'inférence d'IA), chapitre « {titre} », en "
            f"{len(numeros)} morceaux repérés par une ligne entre doubles crochets. Je te demanderai {but}. Le texte anglais "
            f"ne sera pas répété.\n\nRègles, valables pour toutes les réponses : écris en français ; n'utilise que ce que dit "
            f"le texte, n'invente rien et n'ajoute aucun savoir extérieur ; garde tels quels les identifiants, les nombres, "
            f"les unités et les noms de paramètres ; si le texte ne dit pas une chose, ne la dis pas.\n{termes}\n"
            f"Texte anglais :\n----------\n{source}\n----------\n")


def questions(genre: str, numeros: list[int]) -> list[dict]:
    if genre == "glossaire":
        q = [{"role": "glossaire", "morceau_source": n, "consigne":
              f"Relève les termes techniques du morceau [[{n:03d}]], et de lui seul : ceux qu'il définit ou dont il a besoin "
              f"pour être compris. Un terme par ligne, sous la forme : terme anglais | terme français | définition en une "
              f"phrase tirée du texte | [[{n:03d}]]. Ne reprends pas un terme déjà relevé dans une réponse précédente. "
              f"Si le morceau n'apporte aucun terme nouveau, écris seulement : AUCUN TERME NOUVEAU."} for n in numeros]
        q.append({"role": "index", "consigne":
                  "Dresse l'index de l'extrait : tous les termes relevés, classés par ordre alphabétique du terme français, "
                  "un par ligne, sous la forme : terme français (terme anglais) : repères des morceaux où il apparaît. "
                  "N'ajoute aucun terme qui n'a pas été relevé."})
        return q
    q = [{"role": "en-bref", "consigne":
          "Écris l'« en bref » de l'extrait : cinq puces au plus, une phrase chacune, pour quelqu'un qui n'a pas lu le texte. "
          "Commence par ce que l'extrait décide ou définit, pas par son plan."}]
    q += [{"role": "resume", "morceau_source": n, "consigne":
           f"Résume le morceau [[{n:03d}]], et lui seul, en trois à cinq phrases simples, pour un lecteur débutant. Puis écris "
           f"deux questions qu'un débutant se poserait en le lisant, chacune suivie de sa réponse en une ou deux phrases "
           f"tirées du texte. Présente ainsi : la ligne [[{n:03d}]], le résumé, puis « Q : … » et « R : … »."} for n in numeros]
    q.append({"role": "a-retenir", "consigne":
              "Termine par les points à retenir de l'extrait : cinq puces au plus, chacune avec le repère du morceau "
              "d'où elle vient, puis une phrase d'accroche de moins de 200 caractères qui donne envie de lire ce chapitre."})
    return q


def construire(genre: str, numeros: list[int], textes: dict[int, str], titre: str) -> list[dict]:
    if genre not in GENRES:
        raise c.Refus("genre inconnu : glossaire ou resume")
    if not numeros or numeros != list(range(numeros[0], numeros[-1] + 1)) or any(n not in textes for n in numeros):
        raise c.Refus("les morceaux doivent exister et se suivre")
    if ABIMES & set(numeros):
        raise c.Refus("copie anglaise abîmée, à refiger d'abord : " + ", ".join(f"{n:03d}" for n in sorted(ABIMES & set(numeros))))
    commun = contexte(numeros, textes, titre, genre)
    qs = questions(genre, numeros)
    if len(qs) > c.QUESTIONS_MAX:
        raise c.Refus(f"{len(qs)} questions : un canal en pose {c.QUESTIONS_MAX} au plus")
    qs[0]["consigne"] = commun + "\n" + qs[0]["consigne"]
    nom = f"{GENRES[genre]}-{numeros[0]:03d}-{numeros[-1]:03d}"
    fiches = []
    for i, q in enumerate(qs, 1):
        fiche = {"usage": f"{'glossaire' if genre == 'glossaire' else 'résumé et questions-réponses'} de la spécification FLOP, "
                          f"morceaux {numeros[0]:03d} à {numeros[-1]:03d}, question {i} sur {len(qs)} ({q['role']})",
                 "morceau": nom, "chapitre": nom, "genre": genre, "titre": titre, "question": i, "questions": len(qs),
                 "sequestre_max": "1.5", "max_jetons": JETONS_REPONSE, **q}
        fiche.update({"contexte": commun} if i == 1 else {"contexte_de": f"{nom}-q01"})
        fiches.append({"nom": f"{nom}-q{i:02d}", "fiche": fiche})
    c.controler(fiches)
    return fiches


def gn_prevu(fiches: list[dict], questions_posees: int | None = None) -> float:
    lignes = c.budget(fiches)
    return lignes[min(len(lignes), questions_posees or len(lignes)) - 1]["cumul"]


def plan(textes: dict[int, str]) -> str:
    lignes, canaux, total, sautes = [], 0, 0.0, []
    for t in tranches(textes):
        m = t["morceaux"]
        nom = f"{m[0]:03d}-{m[-1]:03d}"
        if t["abimes"]:
            sautes.append(nom)
            lignes.append(f"{nom}  {len(m):>2} morceaux  EN ATTENTE (copie abîmée : {', '.join(f'{n:03d}' for n in t['abimes'])})  {t['titre'][:50]}")
            continue
        try:
            g, r = (construire(genre, m, textes, t["titre"]) for genre in ("glossaire", "resume"))
        except c.Refus as raison:
            sautes.append(nom)
            lignes.append(f"{nom}  {len(m):>2} morceaux  REFUSÉ ({raison})  {t['titre'][:40]}")
            continue
        canaux += 2
        total += gn_prevu(g) + gn_prevu(r)
        lignes.append(f"{nom}  {len(m):>2} morceaux  glossaire {len(g):>2} q. {gn_prevu(g) / 1e6:4.1f} M Gn   résumé {len(r):>2} q. "
                      f"{gn_prevu(r) / 1e6:4.1f} M Gn   {t['titre'][:50]}")
    lignes.append(f"Total : {canaux} canaux prêts, {total / 1e6:.0f} millions de Gn estimés si chaque canal va au bout ; "
                  f"{len(sautes)} tranche(s) en attente.")
    return "\n".join(lignes)


def ecrire(fiches: list[dict], sortie: Path) -> int:
    sortie.mkdir(parents=True, exist_ok=True)
    if any((sortie / f"{f['nom']}.json").exists() for f in fiches):
        return 0
    for f in fiches:
        (sortie / f"{f['nom']}.json").write_text(json.dumps(f["fiche"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return len(fiches)


def principal(arguments: list[str]) -> int:
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("genre", nargs="?", choices=[*GENRES, "tout"])
    a.add_argument("premier", type=int, nargs="?")
    a.add_argument("dernier", type=int, nargs="?")
    a.add_argument("--plan", action="store_true", help="chapitres, tranches et estimation, rien n'est écrit")
    a.add_argument("--apercu", action="store_true")
    a.add_argument("--sortie", type=Path, help="dossier où écrire (jamais la file réelle)")
    o = a.parse_args(arguments)
    textes = lire_morceaux()
    try:
        sortie = c.verifier_sortie(o.sortie) if o.sortie else None
        if o.plan:
            print(plan(textes))
            return 0
        if o.genre == "tout":
            if sortie is None:
                a.error("« tout » demande --sortie DOSSIER")
            ecrites = 0
            for t in tranches(textes):
                if not t["abimes"]:
                    for genre in GENRES:
                        ecrites += ecrire(construire(genre, t["morceaux"], textes, t["titre"]), sortie)
            print(f"{ecrites} fiches écrites dans {sortie}. Rien n'est déposé ni acheté.")
            return 0
        if not o.genre or o.premier is None or not (sortie or o.apercu):
            a.error("donne un genre, une plage de morceaux, et --sortie DOSSIER ou --apercu (ou --plan)")
        numeros = list(range(o.premier, (o.dernier if o.dernier is not None else o.premier) + 1))
        titre = next((ch["titre"] for ch in chapitres(textes) if numeros[0] in ch["morceaux"]), "?")
        fiches = construire(o.genre, numeros, textes, titre)
    except c.Refus as raison:
        print(f"REFUSÉ : {raison}.", file=sys.stderr)
        return 1
    if o.apercu:
        print(c.apercu(fiches))
    if sortie:
        print(f"{ecrire(fiches, sortie)} fiches écrites dans {sortie}. Rien n'est déposé ni acheté.")
    return 0


if __name__ == "__main__":
    raise SystemExit(principal(sys.argv[1:]))
