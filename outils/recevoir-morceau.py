#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Ranger la réponse d'un mineur comme premier jet d'un morceau, et dire ce que la machine y trouve.

Un petit modèle recopie parfois un bout de consigne, réfléchit à voix haute ou répète sa traduction
jusqu'à la limite de longueur. On ne garde que la première traduction : ce qui précède une ligne de
tirets en tête de réponse est écarté, et tout s'arrête à la marque de fin, à une ligne de tirets, ou
au moment où la première ligne revient. Le premier jet va dans `morceaux/brut/NNN.md` (jamais modifié
ensuite) et, s'il n'existe pas encore, dans `morceaux/fr/NNN.md`, qui est le fichier à relire.

    python3 outils/recevoir-morceau.py 3 chemin/vers/yp-003.reponse.txt
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
TIRETS = re.compile(r"^-{5,}$")


def premier_jet(reponse: str) -> str:
    reponse = re.sub(r"(?s)<think>.*?</think>", "", reponse)
    lignes = [ligne.rstrip() for ligne in reponse.strip().splitlines()]
    for i, ligne in enumerate(lignes[:8]):           # consigne recopiée en tête, fermée par une ligne de tirets
        if TIRETS.match(ligne.strip()):
            lignes = lignes[i + 1:]
            break
    while lignes and not lignes[0].strip():
        lignes.pop(0)
    garde: list[str] = []
    for ligne in lignes:
        nu = ligne.strip()
        if nu == "FIN-DE-TRADUCTION" or TIRETS.match(nu) or nu.startswith("Fin du passage"):
            break
        if garde and len(nu) > 20 and nu == garde[0].strip():   # la traduction recommence : on s'arrête
            break
        garde.append(ligne)
    return "\n".join(garde).strip() + "\n"


def principal(numero: int, fichier: Path) -> int:
    return ranger(numero, premier_jet(fichier.read_text(encoding="utf-8")))


def ranger(numero: int, jet: str) -> int:
    """Range un premier jet déjà nettoyé (une réponse entière, ou des parties recollées par recevoir-tout.py)."""
    nom = f"{numero:03d}.md"
    for dossier in ("brut", "fr"):
        (RACINE / "morceaux" / dossier).mkdir(parents=True, exist_ok=True)
    (RACINE / "morceaux" / "brut" / nom).write_text(jet, encoding="utf-8")
    cible = RACINE / "morceaux" / "fr" / nom
    if cible.exists():
        print(f"morceaux/fr/{nom} existe déjà : il n'est pas écrasé (le premier jet est dans morceaux/brut/).")
    else:
        cible.write_text(jet, encoding="utf-8")
    spec = importlib.util.spec_from_file_location("verif", Path(__file__).with_name("verifier-traduction.py"))
    verif = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(verif)
    source = (RACINE / "morceaux" / "en" / nom).read_text(encoding="utf-8")
    anomalies = verif.comparer(f"morceau {numero:03d}", source, cible.read_text(encoding="utf-8"))
    print(f"morceau {numero:03d} : {len(source.split())} mots en anglais, {len(jet.split())} mots dans le premier jet, "
          f"{len(anomalies)} point(s) à regarder")
    for ligne in anomalies:
        print("  " + ligne)
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    raise SystemExit(principal(int(sys.argv[1]), Path(sys.argv[2])))
