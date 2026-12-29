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
ABIMES: set[int] = set()   # 29/12/2026 : copie refigée depuis le dépôt officiel (63, 100, 101, 126, 128, 132, 136, 137, 142)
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
           "d'en dresser le glossaire français, puis d'en écrire un résumé français pour un lecteur débutant, "
           "morceau par morceau, avec des questions-réponses" if genre == "lecture" else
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


# ---------------------------------------------------------------------------------------------------------------
# 28/12/2026 (décision de l'utilisateur) : genre « lecture ». Presque toutes les offres 14b limitent un canal à
# 20 tours. Une seule conversation de 20 questions sur un extrait long (22 morceaux au plus) : le glossaire par
# paires de morceaux, puis le résumé par groupes de morceaux. Règle tenue ici : chaque morceau mis en
# contexte est l'objet d'une question de glossaire ET d'une question de résumé, et n'est donné qu'une fois.
# Préfixe « al- » : rangé avant « chap- » dans la file. Remplace les lots « zg- » et « zr- » (ne pas acheter les deux).
LECTURE_MAX, JETONS_LECTURE, PREFIXE_LECTURE, MODELE_MIN_LECTURE = 22, 1200, "al", 14
# 29/12/2026 (matin) : 93 000, sous GROUPE_MAX_CAR de taches.py (95 000) ; 68 000 avant, sous l'ancienne limite de
# 70 000. La PREMIÈRE fiche (celle qui porte le texte) reste bornée : taches.py refuse une fiche de plus de 70 000
# caractères, et une reprise en cours d'extrait garde 10 000 caractères de marge (REPRISE_MARGE) : 58 000 au plus.
CONSIGNE_LECTURE_MAX, PREMIERE_LECTURE_MAX = 93_000, 58_000
# acheter.mjs compte désormais le contexte sur les jetons réels du dernier reçu (39 000 au plus, réponse à venir et
# 200 jetons de balises compris). Mesuré sur le canal du 29/12 à 4 h (al-064-075, 20 tours) : 3,39 à 3,49 caractères
# par jeton pour le texte envoyé ; glossaires par paire de 670 à 858 jetons, résumés d'un morceau de 158 à 218.
CONTEXTE_MESURE_MAX, CAR_MESURE, JETONS_BALISES = 39_000, 3.35, 200
# Part de la limite de réponse comptée pour la taille de l'extrait. 0,85 (relecture du 28/12 : les réponses en tableau
# vont souvent au plafond ; à 0,6 le canal se serait arrêté « contexte plein » vers le 14e tour, et le reste aurait
# demandé un second canal qui relit tout le texte). L'extrait doit tenir en UN canal dans le cas courant.
REPONSE_PROBABLE = 0.85
# Canal d'essai du 28/12 (al-023-032, 12,4 M Gn) : six glossaires sur dix coupés en pleine ligne à 1 200 jetons (26 à
# 32 lignes de 55 jetons environ). 18 lignes tiennent dans la limite ; au-delà, le modèle garde les termes importants.
TERMES_MAX = 18
# Extrait al-023-032 acheté et rendu en entier le 28/12/2026 à 16 h 22 (canal 0xcf4688129605c698…) : pas racheté.
DEJA_LUS = set(range(23, 33)) | set(range(3, 13))   # al-003-012 : rendu en entier à 17 h 23 (canal 0x3a6ba0a7…)
# 29/12/2026 : 013-021, 033-041 et 042-050 rendus le 28/12 ; 051-059 en cours dans la file (ancien gabarit, laissé tel
# quel). Les glossaires de 035 à 041 sont vides (« AUCUN TERME NOUVEAU ») : à refaire à part.
DEJA_LUS |= set(range(13, 22)) | set(range(33, 60))
# Extraits déposés dans la file le 29/12 à 0 h 15 (al-064-075 … al-181-192) : pas régénérés par « lecture » sans plage.
# 29/12/2026 (matin) : al-064-075 rendu en entier à 4 h 36 (canal 0xd8513a19…, 13,06 M Gn). Les extraits 076 à 125 et
# 143 à 192 sont refaits en plus longs (contexte compté sur les jetons réels) ; al-126-134 et al-135-142 (tableaux
# de correspondance, consignes à part relues par Opus) restent tels qu'ils sont dans la file.
EN_FILE = set(range(126, 143))
DEJA_LUS |= set(range(64, 76))
DEJA_LUS |= EN_FILE
# 29/12/2026 (mesure sur nos achats du 28/12, analyse d'Opus) : le Gn d'un canal vient surtout du texte relu à chaque
# tour. Mesuré : 3,5 à 3,75 caractères par jeton, glossaires de 500 à 950 jetons, résumés de 210 à 330 jetons par
# morceau ; le meilleur canal n'a rempli que 21 000 jetons sur 38 000. L'extrait est donc dimensionné sur les réponses
# attendues, question par question, et non sur 85 % du plafond pour toutes.
JETONS_PAR_TERME, JETONS_RESUME, JETONS_RESUME_COURT = 48, 230, 150     # (55 et 330 avant la mesure du 29/12)
CAR_REPONSE = 3.35         # caractères par jeton de réponse (3,6 avant ; mesuré le 29/12 : 3,0 à 4,0, médiane 3,3)
MARGE_GARDE = 0.93         # part de la garde de contexte d'acheter.mjs qu'un extrait peut viser
# Relecture du 28/12 : 001 est la page de titre et 002 le sommaire (une liste de liens). Rien d'utile à en tirer, et
# 9 000 caractères renvoyés à chaque tour : écartés, comme un morceau déjà lu.
SANS_INTERET = {1, 2}
DEJA_LUS |= SANS_INTERET


def lots(numeros: list[int], combien: int) -> list[list[int]]:
    """Les morceaux, en `combien` groupes qui se suivent, de tailles égales à un près."""
    combien = max(1, min(combien, len(numeros)))
    base, reste = divmod(len(numeros), combien)
    sortie, i = [], 0
    for k in range(combien):
        taille = base + (1 if k < reste else 0)
        sortie.append(numeros[i:i + taille])
        i += taille
    return sortie


def reperes(lot: list[int]) -> str:
    return " et ".join(f"[[{n:03d}]]" for n in lot) if len(lot) <= 2 else f"[[{lot[0]:03d}]] à [[{lot[-1]:03d}]]"


MOTS_BORNE = 7


def bornes(lot: list[int], textes: dict[int, str]) -> str:
    """Les premiers et derniers mots de chaque morceau, cités dans la consigne. Relecture du 28/12 (al-003-012) : le
    modèle 14B se décalait d'un morceau (le glossaire du 009 relevait le 010, celui du 010 le 011), surtout quand des
    morceaux voisins commencent par le même en-tête de tableau. On saute donc les titres et les en-têtes de tableau."""
    phrases, tableau = [], False
    for n in lot:
        lignes = [l.strip() for l in textes[n].split("\n") if l.strip()]
        separateur = [bool(re.fullmatch(r"\|?[\s:|-]+\|?", l)) and "-" in l for l in lignes]
        # Sautés aussi (relecture d'Opus) : les barrières de code ``` (identiques d'un morceau à l'autre) et les lignes
        # entièrement en gras, qui sont le titre du tableau du morceau SUIVANT. Un titre, c'est « # » suivi d'une espace.
        utiles = [l for i, l in enumerate(lignes) if not re.match(r"#{1,6} ", l) and not separateur[i]
                  and not l.startswith("```") and not re.fullmatch(r"\*\*[^*]+\*\*:?", l)
                  and not (i + 1 < len(lignes) and separateur[i + 1])] or lignes
        debut = " ".join(utiles[0].split()[:MOTS_BORNE])
        # Hors tableau, les derniers mots du texte (une dernière ligne peut ne faire qu'un ou deux mots).
        queue = utiles[-1] if utiles[-1].startswith("|") else " ".join(utiles)
        fin = " ".join(queue.split()[-MOTS_BORNE:])
        tableau = tableau or utiles[0].startswith("|") or utiles[-1].startswith("|")
        phrases.append(f"Le morceau [[{n:03d}]] commence par « {debut} » et finit par « {fin} ».")
    return (" ".join(phrases) + (" Ne prends rien avant ni après" if len(lot) == 1 else " Ne prends rien hors de ces morceaux")
            + (", même si le morceau voisin continue le même tableau. " if tableau else ". "))


COURT_CAR = 800
# 29/12/2026 : un extrait de 8 ou 9 morceaux ne donne que 16 ou 18 questions (un glossaire et un résumé par morceau).
# Les tours restants du canal entameraient l'extrait suivant, dont le texte serait alors renvoyé au canal d'après, et
# ainsi de suite. On les emploie à deux produits de plus pour le livret : un « en bref » de tout l'extrait, puis des
# questions de révision par parts de l'extrait. Jamais plus de COMPLEMENTS_MAX : pas de quoi remplir un petit extrait.
COMPLEMENTS_MAX = 4
JETONS_COMPLEMENT = {"bref": 450, "revision": 450}       # réponses attendues (estimation, à mesurer au premier canal)
CORRESPONDANCE = {133, 134, 135}     # tableaux de noms Rust / Lean / Quint : ni valeur ni définition
TERMES_FIXES = {138: 8, 141: 6}      # 138 : bibliographie ; 141 : court, mais six notions distinctes (relecture d'Opus)


def termes_max(lot: list[int], textes: dict[int, str]) -> int:
    """28/12/2026 au soir (relecture d'Opus) : sans la phrase de sortie, le modèle remplit jusqu'au plafond, même sur
    un morceau de dix lignes (052 : 18 termes pour 1 033 caractères, dont 8 déjà relevés). Le plafond suit donc la
    taille du texte : un terme pour 110 caractères environ, 3 au moins, TERMES_MAX au plus."""
    if len(lot) == 1 and lot[0] in TERMES_FIXES:
        return TERMES_FIXES[lot[0]]
    if len(lot) > 1:
        return min(TERMES_MAX, sum(termes_par_morceau(lot, textes).values()))
    return min(TERMES_MAX, max(3, sum(len(textes[n]) for n in lot) // 110))


ETAT_DU_CODE = set(range(178, 191))   # annexe H : tableaux d'état d'avancement (LIVE, PARTIAL, PLANNED, GAP, PENDING…)
# (seconde relecture d'Opus, 29/12 : une phrase par rôle ; DIVERGENT ajouté ; 190 à part, une seule de ses lignes est
# un état d'avancement et elle est coupée dans la copie anglaise locale.)
DEBUT_ETAT = ("Ce tableau dit l'état d'avancement du code, pas la règle : ne présente comme terminé que ce qui est LIVE "
              "sans réserve. ")
PHRASE_ETAT = {
    "glossaire": DEBUT_ETAT + "Quand la ligne d'où vient le terme porte un statut (LIVE, PARTIAL, PLANNED, GAP, PENDING, "
                 "DIVERGENT…), recopie-le entre parenthèses à la fin de la définition.",
    "resume": DEBUT_ETAT + "Pour chaque point que tu cites, recopie son statut exact (LIVE, PARTIAL, PLANNED, GAP, PENDING, "
              "DIVERGENT…) et la réserve qui le suit."}
PHRASE_190 = ("Dans [[190]], seule la ligne « Session capacity units » donne un état d'avancement (PARTIAL), et sa fin manque "
              "dans le texte : ne complète pas la formule coupée. Le reste de [[190]] décrit la composition du runtime.")


def courts(lot: list[int], textes: dict[int, str]) -> str:
    c_ = [n for n in lot if len(textes[n]) < COURT_CAR] if len(lot) > 1 else []
    return f" (une à deux seulement pour {reperes(c_)}, très court)" if c_ else ""


def termes_par_morceau(lot: list[int], textes: dict[int, str]) -> dict[int, int]:
    """29/12/2026 (relecture d'Opus) : dans un glossaire de plusieurs morceaux, chacun a SON plafond, selon sa taille
    (un terme pour 110 caractères, 2 au moins, la moitié de TERMES_MAX au plus). Avant, « 9 termes au plus par morceau »
    était demandé aussi à un morceau de 286 caractères (169) : le modèle était poussé à inventer."""
    return {n: min(TERMES_MAX // 2, TERMES_FIXES.get(n, max(2, len(textes[n]) // 110))) for n in lot}


def phrase_termes(lot: list[int], textes: dict[int, str]) -> str:
    if len(lot) == 1:
        return f"{termes_max(lot, textes)} termes au plus"
    par = termes_par_morceau(lot, textes)
    if len(set(par.values())) == 1:
        return f"{par[lot[0]]} termes au plus par morceau : d’abord ceux du premier, puis ceux du suivant"
    return (f"{par[lot[0]]} termes au plus pour [[{lot[0]:03d}]]"
            + "".join(f"{' et' if n == lot[-1] else ','} {par[n]} pour [[{n:03d}]]" for n in lot[1:])
            + ", dans cet ordre")


def reponse_prevue(q: dict, textes: dict[int, str]) -> int:
    """Jetons de réponse attendus pour une question (mesures du 28/12), jamais plus que le plafond de la fiche."""
    lot = q["morceaux_source"]
    if q["role"] == "glossaire":
        return min(JETONS_LECTURE, termes_max(lot, textes) * JETONS_PAR_TERME)
    if q["role"] in JETONS_COMPLEMENT:
        return JETONS_COMPLEMENT[q["role"]]
    return min(JETONS_LECTURE, sum(JETONS_RESUME_COURT if len(lot) == 1 and len(textes[n]) < COURT_CAR else JETONS_RESUME
                                   for n in lot))


def questions_lecture(numeros: list[int], textes: dict[int, str]) -> list[dict]:
    # Le glossaire par paires de morceaux, ou plus fin quand il reste des tours (20 questions en tout si possible).
    paires = lots(numeros, min(len(numeros), max(-(-len(numeros) // 2), c.QUESTIONS_MAX - len(numeros))))
    # Les résumés prennent tous les tours qui restent (un morceau par question au mieux) : des groupes plus petits
    # donnent de meilleurs résumés, et un canal de 20 tours n'entame pas l'extrait suivant, dont le texte devrait
    # alors être renvoyé au canal d'après.
    groupes = lots(numeros, min(len(numeros), c.QUESTIONS_MAX - len(paires)))
    # (seconde relecture d'Opus, 29/12) Un dernier morceau très court (192 : un pied de page) n'a pas sa question à lui :
    # il est résumé avec le précédent, et la dernière paire de résumés est séparée (toujours 20 questions).
    if len(groupes) > 2 and len(groupes[-1]) == len(groupes[-2]) == 1 and len(textes[groupes[-1][0]]) < COURT_CAR:
        k = max((i for i, g in enumerate(groupes) if len(g) == 2), default=None)
        if k is not None:
            groupes = groupes[:k] + [[n] for n in groupes[k]] + groupes[k + 1:-2] + [groupes[-2] + groupes[-1]]
    q = [{"role": "glossaire", "morceau_source": lot[0], "morceaux_source": lot, "consigne":
          bornes(lot, textes) +
          f"Relève les termes techniques {'du morceau' if len(lot) == 1 else 'des morceaux'} {reperes(lot)}, et "
          f"{'de lui seul' if len(lot) == 1 else 'd’eux seuls'} : ceux qui y sont définis ou dont on a besoin pour "
          f"{'le' if len(lot) == 1 else 'les'} comprendre. "
          f"Un terme par ligne, sous la forme : terme anglais | terme français | définition "
          # 29/12 (relecture d'Opus) : pour une paire, le plafond est donné PAR MORCEAU. « 18 en tout » a été dépassé
          # deux fois le 28/12 (40 et 35 lignes, coupées à 1 200 jetons) : le second morceau aurait pu manquer.
          f"en une phrase tirée du texte | repère du morceau. "
          f"{'' if len(lot) == 1 else 'Le repère est celui du morceau où le terme est écrit. '}"
          f"{phrase_termes(lot, textes)}, chacun une seule fois : garde "
          f"les plus importants et écris chaque ligne en entier. S'il y en a moins, arrête-toi avant. Pour un sigle ou "
          f"un symbole, recopie le sens que donne le texte de "
          f"{'ce morceau' if len(lot) == 1 else 'ces morceaux'} ; s'il ne le donne pas, écarte le terme. "
          f"Écarte les mots courants, "
          f"les références (arXiv, numéros d'annexe, de décision ou de ticket) et les noms de fichiers. Respecte les "
          f"« Termes imposés ». Si le texte emploie un autre terme sans le définir, dis à quoi il y sert, sans rien inventer. "
          f"Avant d'écrire une ligne, vérifie que le terme figure bien dans "
          f"{'ce morceau' if len(lot) == 1 else 'ces morceaux'} et dans aucune de tes réponses précédentes."}
         # (28/12 au soir : plus de « S'il n'y a aucun terme nouveau, écris seulement : AUCUN TERME NOUVEAU ». À la
         # reprise de al-033-041 dans un second canal, sept glossaires sur sept ont pris cette sortie.)
         for lot in paires]
    # (Relecture du 28/12 : pas de question « index ». Un index de 21 morceaux ne tient pas dans une réponse, et il se
    # tire du glossaire par un script, sans rien acheter.)
    q += [{"role": "resume", "morceau_source": lot[0], "morceaux_source": lot, "consigne":
           bornes(lot, textes) +
           f"Résume {'le morceau' if len(lot) == 1 else 'les morceaux'} {reperes(lot)} pour un lecteur débutant : "
           f"{'' if len(lot) == 1 else 'pour chacun, '}la ligne de son repère, puis "
           f"{'une à deux' if len(lot) == 1 and len(textes[lot[0]]) < COURT_CAR else 'trois à cinq'} phrases simples{courts(lot, textes)}, puis une question qu'un débutant se poserait en le lisant, suivie de sa réponse en une "
           f"ou deux phrases tirées du texte (« Q : … » et « R : … »). Cite au moins deux nombres ou noms de "
           f"paramètres du morceau s'il en contient, avec leur sens exact (minimum, maximum ou valeur fixe), et ce qui "
           f"est obligatoire ou encore ouvert. Ne commence pas par « Ce morceau » ; pas de simple liste de termes. "
           f"N'utilise que ce que dit le texte."}
          for lot in groupes]
    # 29/12/2026 (relecture d'Opus) : 133 à 135 sont des tableaux de correspondance de noms (Rust, Lean, Quint), sans
    # valeur ni définition. Les consignes ordinaires (« définition tirée du texte », « sens exact ») y poussaient à
    # inventer : ils ont les leurs.
    for x in q:
        lot = x["morceaux_source"]
        if set(lot) & ETAT_DU_CODE and x["role"] in ("glossaire", "resume"):
            # 29/12/2026 (relecture d'Opus) : sans cette phrase, un résumé présente comme fait ce qui est PLANNED ou GAP.
            etat = sorted(set(lot) & ETAT_DU_CODE - {190})
            if etat:
                phrase = PHRASE_ETAT[x["role"]]
                x["consigne"] += " " + (phrase if etat == lot else phrase.replace(
                    "Ce tableau dit", f"Pour {reperes(etat)} : ce tableau dit"))
            if 190 in lot:
                x["consigne"] += " " + PHRASE_190
        if not set(lot) <= CORRESPONDANCE:
            if lot == [138] and x["role"] == "glossaire":     # bibliographie : presque aucune définition
                x["consigne"] = x["consigne"].replace("définition en une phrase tirée du texte",
                                                      "ce que le texte en dit, ou le thème sous lequel il est cité")
            continue
        if x["role"] == "glossaire":
            x["consigne"] = bornes(lot, textes) + (
                "Ce tableau donne, pour un même paramètre du protocole, le nom qu'il porte dans trois langages : Rust "
                "(runtime), Lean (lean-proofs) et Quint (formal-specs). Il ne donne ni valeur ni définition : n'en écris "
                "aucune. Une ligne par paramètre, sous la forme : nom du paramètre | nom français | Rust : … ; Lean : … ; "
                "Quint : … | repère du morceau. Le nom français traduit seulement les mots de l'identifiant, en respectant "
                "les « Termes imposés ». Recopie les identifiants sans rien y changer, et « — » quand la case porte « — ». "
                f"{TERMES_MAX} lignes au plus : d'abord celles qui ont un nom en Lean ou en Quint, puis les autres dans "
                "l'ordre du tableau. Reprends un paramètre même s'il figure déjà dans une réponse précédente.")
        else:
            x["consigne"] = bornes(lot, textes) + (
                "Explique ce tableau à un lecteur débutant : la ligne de son repère, puis deux à quatre phrases simples. "
                "Dis qu'il donne le nom d'un même paramètre en Rust (runtime), en Lean (lean-proofs) et en Quint "
                "(formal-specs), de quels sujets parlent ses lignes d'après leurs noms, et cite deux exemples complets en "
                "recopiant les identifiants. Puis une question de débutant et sa réponse tirée du tableau (« Q : … » et "
                "« R : … »). Ce tableau ne donne aucune valeur : n'en cite aucune, et ne dis pas pourquoi une case porte "
                "« — ». "
                + ("Dis aussi ce qu'annonce la phrase qui suit le tableau : des valeurs de structure, des formules et des "
                   "constantes qui ne font pas partie du contrat numérique vérifié par machine. " if 135 in lot else "")
                + "N'utilise que ce que dit le texte.")
    manque = c.QUESTIONS_MAX - len(q)
    if 0 < manque <= COMPLEMENTS_MAX:
        noms = sorted(CORRESPONDANCE & set(numeros))
        a_reviser = [n for n in numeros if n not in CORRESPONDANCE and n != 138] or numeros    # 138 : bibliographie
        q.append({"role": "bref", "morceau_source": numeros[0], "morceaux_source": numeros, "consigne":
                  f"Écris l'« en bref » de tout l'extrait (morceaux {reperes(numeros)}) pour l'en-tête d'un livret : six à "
                  f"huit phrases simples, dans l'ordre du texte, qui disent ce que ces morceaux fixent et à quoi cela "
                  f"sert. Cite quatre nombres ou noms de paramètres au moins, chacun avec le repère de son morceau et "
                  f"son sens exact (minimum, maximum ou valeur fixe). Ne recopie pas tes résumés précédents phrase pour "
                  f"phrase ; pas de liste à puces. "
                  + (f"{'Le morceau' if len(noms) == 1 else 'Les morceaux'} {reperes(noms)} "
                     f"{'tient' if len(noms) == 1 else 'tiennent'} en une phrase : "
                     f"{'il donne' if len(noms) == 1 else 'ils donnent'} les noms des paramètres dans trois langages. "
                     if noms else "")
                  + "N'utilise que ce que dit le texte."})
        q += [{"role": "revision", "morceau_source": lot[0], "morceaux_source": lot, "consigne":
               f"Prépare cinq questions de révision sur {'le morceau' if len(lot) == 1 else 'les morceaux'} "
               f"{reperes(lot)}, et sur {'lui seul' if len(lot) == 1 else 'eux seuls'}, pour un lecteur qui vient de "
               f"{'le' if len(lot) == 1 else 'les'} lire. Pour chacune : une ligne « Q : … », une ligne « R : … » d'une "
               f"ou deux phrases tirées du texte, puis le repère du morceau où se trouve la réponse. Chaque question "
               f"porte sur un point différent (par exemple une valeur et son unité, qui paie ou qui reçoit, ce qui est "
               f"obligatoire, ce qui reste ouvert, si le texte le dit) et sa réponse doit se trouver dans le texte : "
               f"traduis-la en français, sans changer les nombres, les unités ni les identifiants. Ne reprends aucune des "
               f"questions « Q : » de tes résumés précédents. N'utilise que ce que dit le texte."}
              for lot in lots(a_reviser, manque - 1)]
    return q


def construire_lecture(numeros: list[int], textes: dict[int, str], titre: str) -> list[dict]:
    if not numeros or numeros != list(range(numeros[0], numeros[-1] + 1)) or any(n not in textes for n in numeros):
        raise c.Refus("les morceaux doivent exister et se suivre")
    if ABIMES & set(numeros):
        raise c.Refus("copie anglaise abîmée, à refiger d'abord : " + ", ".join(f"{n:03d}" for n in sorted(ABIMES & set(numeros))))
    if len(numeros) > LECTURE_MAX:
        raise c.Refus(f"{len(numeros)} morceaux : {LECTURE_MAX} au plus par canal")
    commun = contexte(numeros, textes, titre, "lecture")
    qs = questions_lecture(numeros, textes)
    if len(qs) > c.QUESTIONS_MAX:
        raise c.Refus(f"{len(qs)} questions : un canal en pose {c.QUESTIONS_MAX} au plus")
    couverts = [sorted(n for q in qs if q["role"] == role for n in q["morceaux_source"]) for role in ("glossaire", "resume")]
    if couverts != [numeros, numeros]:
        raise c.Refus("chaque morceau doit avoir sa question de glossaire et sa question de résumé")
    qs[0]["consigne"] = commun + "\n" + qs[0]["consigne"]
    total = len(c.SEPARATEUR.join(q["consigne"] for q in qs))
    if total > CONSIGNE_LECTURE_MAX:
        raise c.Refus(f"questions réunies : {total} caractères, plus que {CONSIGNE_LECTURE_MAX}")
    # Le calcul d'acheter.mjs (jetons réels du reçu, plus la réponse à venir), avec les réponses attendues
    # question par question (la dernière ne compte pas : la garde regarde ce qui est déjà envoyé).
    prevues = sum(reponse_prevue(q, textes) for q in qs[:-1])
    jetons = (total + prevues * CAR_REPONSE) / CAR_MESURE + JETONS_BALISES + JETONS_LECTURE
    if jetons > CONTEXTE_MESURE_MAX * MARGE_GARDE:
        raise c.Refus(f"contexte final probable de {jetons:.0f} jetons, trop près de la limite de {CONTEXTE_MESURE_MAX}")
    if len(qs[0]["consigne"]) > PREMIERE_LECTURE_MAX:
        raise c.Refus(f"première question de {len(qs[0]['consigne'])} caractères, plus que {PREMIERE_LECTURE_MAX}")
    nom = f"{PREFIXE_LECTURE}-{numeros[0]:03d}-{numeros[-1]:03d}"
    fiches = []
    for i, q in enumerate(qs, 1):
        fiche = {"usage": f"glossaire et résumé de la spécification FLOP, morceaux {numeros[0]:03d} à {numeros[-1]:03d}, "
                          f"question {i} sur {len(qs)} ({q['role']})",
                 "morceau": nom, "chapitre": nom, "genre": "lecture", "titre": titre, "question": i, "questions": len(qs),
                 "sequestre_max": "1.5", "max_jetons": JETONS_LECTURE, "modele_min": MODELE_MIN_LECTURE, **q}
        fiche.update({"contexte": commun} if i == 1 else {"contexte_de": f"{nom}-q01"})
        fiches.append({"nom": f"{nom}-q{i:02d}", "fiche": fiche})
    return fiches


def tranches_lecture(textes: dict[int, str]) -> list[dict]:
    """Les morceaux sains, à la suite, en extraits aussi longs que les limites le permettent (LECTURE_MAX au plus).
    Une suite s'arrête à un morceau abîmé ou manquant ; un extrait peut réunir des chapitres voisins."""
    titres = {n: ch["titre"] for ch in chapitres(textes) for n in ch["morceaux"]}
    # DEJA_LUS : morceaux dont l'extrait a déjà été acheté et rendu ; ils coupent les suites comme un morceau abîmé.
    sains, sortie, suites = [n for n in sorted(textes) if n not in ABIMES and n not in DEJA_LUS], [], []
    for n in sains:
        if suites and n == suites[-1][-1] + 1:
            suites[-1].append(n)
        else:
            suites.append([n])

    def essai(lot: list[int]) -> dict:
        titre = " ; ".join(dict.fromkeys(titres[n] for n in lot))[:300]
        try:
            return {"morceaux": lot, "titre": titre, "fiches": construire_lecture(lot, textes, titre)}
        except c.Refus as raison:
            return {"morceaux": lot, "titre": titre, "refus": str(raison)}

    # 29/12/2026 : une suite est coupée en parts ÉGALES (à un morceau près), le moins de parts possible. Avant, on
    # prenait le plus long extrait possible puis le reste : 14 + 14 + 8, dont un dernier canal à 16 questions.
    for suite in suites:
        for parts in range(-(-len(suite) // LECTURE_MAX), len(suite) + 1):
            essais = [essai(lot) for lot in lots(suite, parts)]
            if all("fiches" in e for e in essais) or parts == len(suite):
                sortie += essais
                break
    return sortie


def gn_lecture(fiches: list[dict], textes: dict[int, str] | None = None) -> float:
    """Gn probable du canal, avec la formule mesurée (c.gn) et les réponses attendues (ou REPONSE_PROBABLE sans textes)."""
    cumul, total = 0.0, 0.0
    for f in fiches:
        reponse = reponse_prevue(f["fiche"], textes) if textes else JETONS_LECTURE * REPONSE_PROBABLE
        cumul += len(f["fiche"]["consigne"]) / CAR_REPONSE + reponse
        total += c.gn(cumul)
    return total


def plan_lecture(textes: dict[int, str]) -> str:
    lignes, total, canaux = [], 0.0, 0
    for t in tranches_lecture(textes):
        m = t["morceaux"]
        if "refus" in t:
            lignes.append(f"{m[0]:03d}-{m[-1]:03d}  REFUSÉ ({t['refus']})")
            continue
        car = len(c.SEPARATEUR.join(f["fiche"]["consigne"] for f in t["fiches"]))
        canaux, total = canaux + 1, total + gn_lecture(t["fiches"], textes)
        lignes.append(f"{m[0]:03d}-{m[-1]:03d}  {len(m):>2} morceaux  {len(t['fiches']):>2} questions  {car:>6} caractères  "
                      f"{gn_lecture(t['fiches'], textes) / 1e6:4.1f} M Gn  {t['titre'][:60]}")
    lignes.append(f"Total : {canaux} canaux, {total / 1e6:.0f} millions de Gn estimés si chaque canal va au bout.")
    return "\n".join(lignes)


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
    a.add_argument("genre", nargs="?", choices=[*GENRES, "tout", "lecture"])
    a.add_argument("--plan-lecture", action="store_true", help="les extraits du genre « lecture » et leur estimation")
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
        if o.plan_lecture:
            print(plan_lecture(textes))
            return 0
        if o.genre == "lecture" and o.premier is None:
            if sortie is None:
                a.error("« lecture » sans plage demande --sortie DOSSIER")
            # (8 depuis les bornes citées du 28/12, qui allongent les consignes : 143-150 et 151-158 font 8 morceaux.)
            # Les suites de moins de 8 morceaux (annexes isolées entre deux morceaux abîmés) restent aux lots zg/zr :
            # leur contexte est trop court pour valoir un canal de ce genre.
            ecrites = sum(ecrire(t["fiches"], sortie) for t in tranches_lecture(textes) if "fiches" in t and len(t["morceaux"]) >= 8)
            print(f"{ecrites} fiches écrites dans {sortie}. Rien n'est déposé ni acheté.")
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
        if o.genre == "lecture":      # même titre que « lecture » sans plage : les chapitres de l'extrait, à la suite
            titres = {n: ch["titre"] for ch in chapitres(textes) for n in ch["morceaux"]}
            titre = " ; ".join(dict.fromkeys(titres[n] for n in numeros if n in titres))[:300] or titre
        fiches = construire_lecture(numeros, textes, titre) if o.genre == "lecture" else construire(o.genre, numeros, textes, titre)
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
