#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Tout remettre à jour avant un envoi sur GitHub, en une seule commande.

Dans l'ordre : contrôler les traductions, récrire PROVENANCE.md (si le dossier des fiches de
l'agent est donné), mettre à jour le compteur du README, assembler les documents, produire les
pages HTML, puis copier dans `_envoi/` les fichiers à envoyer — et seulement ceux-là — rangés en
lots de moins de cent fichiers, parce que la page d'envoi de GitHub n'en accepte pas plus à la
fois. Rien n'est envoyé nulle part : ce script ne fait qu'écrire des fichiers dans ce dossier.
Il s'arrête au premier contrôle qui échoue.

    python3 outils/preparer-envoi.py CHEMIN/VERS/LE/DOSSIER/DES/FICHES
    python3 outils/preparer-envoi.py            # sans toucher à PROVENANCE.md
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

OUTILS = Path(__file__).resolve().parent
RACINE = OUTILS.parent
ENVOI = RACINE / "_envoi"
PAR_LOT = 90

# La liste de ce qui est publié. Tout ce qui n'est pas ici reste sur la machine.
A_LA_RACINE = (
    "README.md", "LICENSE", "AVIS-LICENCE.md", "GLOSSAIRE.md", "SOURCE.json", "PROVENANCE.md",
    "FLOP-fr.md", "SPECIFICATION-fr.md",
    "index.html", "FLOP-fr.html", "SPECIFICATION-fr.html", "PROVENANCE.html",
)
# Ce qui ne doit jamais se trouver dans un fichier publié.
INTERDITS = re.compile(r"/home/|/mnt/c/|C:\\\\Users|ntfy\.sh|[\w.+-]+@[\w-]+\.(?:com|fr|net|org)\b")


def lancer(*arguments: str) -> int:
    print(f"\n→ {arguments[0]}{' --morceaux' if '--morceaux' in arguments else ''}", flush=True)
    return subprocess.run([sys.executable, str(OUTILS / arguments[0]), *arguments[1:]]).returncode


def lots() -> list:
    """(nom du lot, liste de fichiers) — chaque lot tient en un seul envoi."""
    racine = [RACINE / nom for nom in A_LA_RACINE if (RACINE / nom).exists()]
    for dossier, motif in (("en", "*.md"), ("fr", "*.md"), ("outils", "*.py")):
        racine += sorted((RACINE / dossier).glob(motif))
    traduits = sorted((RACINE / "morceaux" / "fr").glob("*.md")) + sorted((RACINE / "morceaux" / "brut").glob("*.md"))
    anglais = sorted((RACINE / "morceaux" / "en").glob("*.md"))
    sortie, numero = [], 1
    for nom, fichiers in (("pages-et-outils", racine), ("morceaux-traduits", traduits), ("morceaux-anglais", anglais)):
        for debut in range(0, len(fichiers), PAR_LOT):
            sortie.append((f"lot-{numero}-{nom}", fichiers[debut:debut + PAR_LOT]))
            numero += 1
    return sortie


def copier() -> int:
    if ENVOI.exists():
        shutil.rmtree(ENVOI)          # uniquement ce dossier, que ce script a lui-même créé
    suspects = []
    print()
    for nom, fichiers in lots():
        for fichier in fichiers:
            cible = ENVOI / nom / fichier.relative_to(RACINE)
            cible.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(fichier, cible)
            if fichier == Path(__file__).resolve():
                continue                  # ce script-ci contient le motif qu'il cherche
            for trouve in sorted(set(INTERDITS.findall(fichier.read_text(encoding="utf-8", errors="replace")))):
                suspects.append(f"{fichier.relative_to(RACINE)} contient « {trouve} »")
        print(f"_envoi/{nom} : {len(fichiers)} fichiers")
    if suspects:
        print("\nÀ REGARDER avant d'envoyer — ces fichiers contiennent quelque chose qui ressemble à un "
              "chemin de la machine ou à une adresse :")
        for ligne in suspects:
            print("  " + ligne)
        return 1
    return 0


def main() -> int:
    fiches = sys.argv[1:2]
    etapes = [("verifier-traduction.py",), ("verifier-traduction.py", "--morceaux")]
    if fiches:
        etapes.append(("provenance.py", fiches[0]))
    etapes += [("avancement.py", "--readme"), ("assembler.py",), ("assembler-spec.py",), ("rendre-html.py",)]
    for etape in etapes:
        if lancer(*etape):
            print(f"\nARRÊT : « {etape[0]} » signale un problème. Rien d'autre n'a été fait ; "
                  "corriger d'abord, puis relancer.")
            return 1
    if copier():
        return 1
    if not fiches:
        print("\nAttention : PROVENANCE.md n'a pas été récrit (aucun dossier de fiches donné).")
    print("\nTout est à jour. Les fichiers à envoyer sont dans _envoi/, lot par lot.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
