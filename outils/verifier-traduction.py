#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Comparer chaque page traduite à sa source figée.

Ce que la machine sait vérifier, elle doit le vérifier : une puce disparue, un nombre
recopié de travers, un identifiant de protocole « traduit » par mégarde. Ce que la machine
ne sait pas juger — la justesse de la langue — reste au relecteur, et c'est justement pour
lui laisser du temps que le reste est automatisé.

    python3 outils/verifier-traduction.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent

# Tout ce qui doit traverser la traduction sans être touché.
IDENTIFIANTS = re.compile(
    r"\b(?:D-\d{4}|R\d+\.\d+[a-z]?|PoUI|HTLC|HARD|SOFT|TEE|GFLOP/s|FLOPs?)\b"
)
# Les nombres sont comparés en valeur, pas en écriture : l'anglais écrit « 10,000 » et
# « 2.5% » là où le français écrit « 10 000 » et « 2,5 % ». Comparer les chaînes
# signalerait chaque conversion correcte et laisserait passer les vraies erreurs.
NOMBRE_EN = re.compile(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?")
# Un ordinal anglais — « 19th century », « 5th halving » — se rend en français par un
# chiffre romain ou un mot. Le compter comme une valeur produirait un écart à chaque fois
# que la traduction est juste.
ORDINAL_EN = re.compile(r"\b\d+(?:st|nd|rd|th)\b")
# Le groupe de milliers doit s'arrêter net : sans la garde finale, « T1 2027 » se lit
# « 1 202 » suivi de « 7 », et la traduction paraît avoir perdu une année.
NOMBRE_FR = re.compile(r"\d{1,3}(?:[\s\u202f\u00a0]\d{3})+(?:,\d+)?(?!\d)|\d+(?:,\d+)?")
# Une virgule de milliers anglaise restée dans le texte français : « 10,000 » s'y lit
# « dix ». C'est l'erreur d'un facteur mille, et elle est invisible à la relecture.
MILLIERS_ANGLAIS = re.compile(r"\d{1,3},\d{3}\b")


def structure(texte: str) -> dict:
    return {
        "titres": [l.split(" ", 1)[0] for l in texte.splitlines() if re.match(r"^#{1,6} ", l)],
        "puces": len([l for l in texte.splitlines() if l.lstrip().startswith("- ")]),
        "tableaux": len([l for l in texte.splitlines() if l.lstrip().startswith("|")]),
    }


def compter(motif: re.Pattern, texte: str) -> dict:
    compte: dict = {}
    for trouve in motif.findall(texte):
        compte[trouve] = compte.get(trouve, 0) + 1
    return compte


def valeurs(texte: str, anglais: bool) -> dict:
    """Les nombres du texte, ramenés à leur valeur numérique."""
    compte: dict = {}
    if anglais:
        texte = ORDINAL_EN.sub(" ", texte)
    for brut in (NOMBRE_EN if anglais else NOMBRE_FR).findall(texte):
        net = brut.replace(",", "") if anglais else re.sub(r"[\s\u202f\u00a0]", "", brut).replace(",", ".")
        try:
            valeur = float(net)
        except ValueError:
            continue
        compte[valeur] = compte.get(valeur, 0) + 1
    return compte


def formater(valeur: float) -> str:
    return str(int(valeur)) if valeur == int(valeur) else str(valeur)


def verifier(nom: str) -> list:
    en = (RACINE / "en" / f"{nom}.md").read_text(encoding="utf-8")
    fr_chemin = RACINE / "fr" / f"{nom}.md"
    if not fr_chemin.exists():
        return [f"{nom} : pas encore traduite"]
    fr = fr_chemin.read_text(encoding="utf-8")
    anomalies: list = []

    se, sf = structure(en), structure(fr)
    if se["titres"] != sf["titres"]:
        anomalies.append(
            f"{nom} : hiérarchie des titres différente — "
            f"{'/'.join(se['titres'])} contre {'/'.join(sf['titres'])}"
        )
    for cle in ("puces", "tableaux"):
        if se[cle] != sf[cle]:
            anomalies.append(f"{nom} : {cle} — {se[cle]} en anglais, {sf[cle]} en français")

    ie, if_ = compter(IDENTIFIANTS, en), compter(IDENTIFIANTS, fr)
    for jeton in sorted(set(ie) | set(if_)):
        if ie.get(jeton, 0) != if_.get(jeton, 0):
            anomalies.append(
                f"{nom} : identifiant « {jeton} » — {ie.get(jeton, 0)} fois en anglais, "
                f"{if_.get(jeton, 0)} fois en français"
            )

    for reste in sorted(set(MILLIERS_ANGLAIS.findall(fr))):
        anomalies.append(
            f"{nom} : « {reste} » garde la virgule de milliers anglaise ; en français elle "
            "se lit comme une décimale. Écrire une espace insécable."
        )

    ve, vf = valeurs(en, True), valeurs(fr, False)
    for valeur in sorted(set(ve) | set(vf)):
        if ve.get(valeur, 0) != vf.get(valeur, 0):
            anomalies.append(
                f"{nom} : la valeur {formater(valeur)} apparaît {ve.get(valeur, 0)} fois en "
                f"anglais et {vf.get(valeur, 0)} fois en français"
            )

    return anomalies


def main() -> int:
    pages = sorted(p.stem for p in (RACINE / "en").glob("*.md"))
    total, traduites = [], 0
    for nom in pages:
        anomalies = verifier(nom)
        if (RACINE / "fr" / f"{nom}.md").exists():
            traduites += 1
        total.extend(anomalies)
    for ligne in total:
        print(ligne)
    print(f"\n{traduites}/{len(pages)} pages traduites, {len(total)} point(s) à regarder.")
    return 1 if any("pas encore traduite" not in l for l in total) else 0


if __name__ == "__main__":
    sys.exit(main())
