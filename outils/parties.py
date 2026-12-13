#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Couper un morceau en parties d'au plus N caractères, et recoller les traductions des parties.

Pourquoi (12/12/2026) : l'outil officiel du testnet laisse 60 secondes au mineur pour rendre sa réponse. Un
morceau entier (jusqu'à 1 500 jetons de traduction) n'y tient pas toujours ; une partie de 1 000 caractères, si.

Une partie est une suite de paragraphes entiers. Un paragraphe trop long est coupé au plus près de sa forme :
un tableau entre deux rangées (l'en-tête est répété dans chaque partie, puis retiré au recollage), une liste
entre deux lignes, un long paragraphe entre deux phrases. Chaque partie dit comment elle se rattache à la
précédente (`jonction`), si bien que recoller les parties ANGLAISES redonne le morceau d'origine, au caractère
près : c'est ce que vérifie `python3 outils/parties.py` lancé seul.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SEPARATEUR = re.compile(r"^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?$")


def _paragraphes(texte: str) -> list[str]:
    """Paragraphes séparés par une ligne vide ; un bloc de code (```) n'est jamais coupé."""
    blocs, courant, dans_code = [], [], False
    for ligne in texte.strip().split("\n"):
        if ligne.strip().startswith("```"):
            dans_code = not dans_code
        if not ligne.strip() and not dans_code:
            if courant:
                blocs.append("\n".join(courant))
                courant = []
            continue
        courant.append(ligne)
    if courant:
        blocs.append("\n".join(courant))
    return blocs


def _est_tableau(bloc: str) -> bool:
    lignes = bloc.split("\n")
    return len(lignes) >= 3 and all(l.lstrip().startswith("|") for l in lignes) and bool(SEPARATEUR.match(lignes[1].strip()))


def _paquets(elements: list[str], maxi: int, colle: str, fixe: int = 0) -> list[str]:
    """Regroupe des éléments (lignes, phrases) en paquets d'au plus `maxi` caractères, `fixe` déjà pris."""
    paquets, courant = [], []
    for e in elements:
        if courant and fixe + len(colle.join(courant + [e])) > maxi:
            paquets.append(colle.join(courant))
            courant = []
        courant.append(e)
    if courant:
        paquets.append(colle.join(courant))
    return paquets


def _couper_bloc(bloc: str, maxi: int) -> list[dict]:
    """Un paragraphe trop long → plusieurs bouts {"texte", "jonction", "entete"} (le premier se rattache par une ligne vide)."""
    if _est_tableau(bloc):
        lignes = bloc.split("\n")
        entete = "\n".join(lignes[:2])
        bouts = _paquets(lignes[2:], maxi, "\n", fixe=len(entete) + 1)
        return [{"texte": entete + "\n" + b, "jonction": "\n\n" if i == 0 else "\n", "entete": i > 0} for i, b in enumerate(bouts)]
    if "```" in bloc:
        return [{"texte": bloc, "jonction": "\n\n", "entete": False}]          # un bloc de code reste entier
    if "\n" in bloc:
        bouts = []
        for i, paquet in enumerate(_paquets(bloc.split("\n"), maxi, "\n")):
            if len(paquet) > maxi and "\n" not in paquet:                       # une seule ligne, trop longue
                for j, phrase in enumerate(_paquets(re.split(r"(?<=[.;:]) (?=\S)", paquet), maxi, " ")):
                    bouts.append({"texte": phrase, "jonction": "\n" if j == 0 else " ", "entete": False})
            else:
                bouts.append({"texte": paquet, "jonction": "\n", "entete": False})
        bouts[0]["jonction"] = "\n\n"
        return bouts
    bouts = [{"texte": p, "jonction": " ", "entete": False} for p in _paquets(re.split(r"(?<=[.;:]) (?=\S)", bloc), maxi, " ")]
    bouts[0]["jonction"] = "\n\n"
    return bouts


def couper(texte: str, maxi: int = 1000, minimum: int = 250) -> list[dict]:
    """Les parties d'un morceau : [{"texte", "jonction", "entete"}]. `jonction` : ce qui sépare la partie de la
    précédente au recollage ; `entete` : la partie commence par l'en-tête répété d'un tableau (deux lignes à retirer)."""
    parties: list[dict] = []
    for bloc in _paragraphes(texte):
        if len(bloc) > maxi:
            parties.extend(_couper_bloc(bloc, maxi))
            parties[-1]["ferme"] = True          # rien ne s'ajoute après un bout de paragraphe coupé
            continue
        derniere = parties[-1] if parties else None
        if derniere and not derniere.get("ferme") and len(derniere["texte"]) + 2 + len(bloc) <= maxi:
            derniere["texte"] += "\n\n" + bloc
        else:
            parties.append({"texte": bloc, "jonction": "\n\n", "entete": False})
    for p in parties:
        p.pop("ferme", None)
    # Une partie minuscule (un titre seul, une fin de liste) ne vaut pas un achat : elle rejoint sa voisine, quitte
    # à dépasser un peu la taille visée. Jamais à travers un en-tête de tableau répété.
    i = 0
    while i < len(parties) and len(parties) > 1:
        p = parties[i]
        if len(p["texte"]) >= minimum or p["entete"]:
            i += 1
            continue
        suivante = parties[i + 1] if i + 1 < len(parties) else None
        if suivante and not suivante["entete"]:
            suivante["texte"] = p["texte"] + suivante["jonction"] + suivante["texte"]
            suivante["jonction"] = p["jonction"]
            del parties[i]
        elif i > 0:
            parties[i - 1]["texte"] += p["jonction"] + p["texte"]
            del parties[i]
        else:
            i += 1
    return parties


def recoller(textes: list[str], parties: list[dict]) -> str:
    """Recolle les textes (anglais ou traduits) des parties, dans l'ordre, selon leurs jonctions."""
    sortie = ""
    for i, (texte, partie) in enumerate(zip(textes, parties)):
        texte = texte.strip("\n")
        if partie.get("entete"):
            lignes = texte.split("\n")
            if len(lignes) >= 2 and SEPARATEUR.match(lignes[1].strip()):
                texte = "\n".join(lignes[2:])
        sortie += texte if i == 0 else partie.get("jonction", "\n\n") + texte
    return sortie.strip() + "\n"


def suffixe(i: int) -> str:
    """0 → -p01, 1 → -p02… (l'ordre alphabétique des fichiers suit l'ordre des parties ; pas de lettre seule :
    yp-018b et yp-018c existent déjà, ce sont d'anciens seconds dépôts du morceau 18 entier)."""
    return f"-p{i + 1:02d}"


if __name__ == "__main__":
    maxi = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    ecarts = total = plus_longues = 0
    for fichier in sorted((RACINE / "morceaux" / "en").glob("[0-9][0-9][0-9].md")):
        source = fichier.read_text(encoding="utf-8")
        parties = couper(source, maxi)
        total += len(parties)
        plus_longues += sum(len(p["texte"]) > maxi for p in parties)
        normal = "\n".join(l.rstrip() for l in re.sub(r"\n{3,}", "\n\n", source.strip()).split("\n")) + "\n"
        refait = "\n".join(l.rstrip() for l in recoller([p["texte"] for p in parties], parties).split("\n"))
        if refait != normal:
            ecarts += 1
            print(f"ÉCART {fichier.name}")
    print(f"{total} parties d'au plus {maxi} caractères ; {plus_longues} dépassent (ligne ou bloc de code insécable) ; "
          f"{ecarts} morceau(x) mal recollé(s)")
    raise SystemExit(1 if ecarts else 0)
