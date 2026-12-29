#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Comparer chaque page traduite à sa source figée.

Ce que la machine sait vérifier, elle doit le vérifier : une puce disparue, un nombre
recopié de travers, un identifiant de protocole « traduit » par mégarde. Ce que la machine
ne sait pas juger — la justesse de la langue — reste au relecteur, et c'est justement pour
lui laisser du temps que le reste est automatisé.

    python3 outils/verifier-traduction.py              # les pages
    python3 outils/verifier-traduction.py --morceaux   # les morceaux de la spécification
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent

# Tout ce qui doit traverser la traduction sans être touché.
IDENTIFIANTS = re.compile(
    r"\b(?:D-\d{4}|R\d+\.\d+[a-z]?|PoUI|PoI|HTLC|HARD|SOFT|TEE|GFLOP/s|FLOPs?)\b"
    r"|(?<![\d.,])\d{4}\.\d{4,5}(?!\d|,\d)"
)
# Un identifiant arXiv (2501.16007) n'est pas un nombre : il garde son point en français.
# Il est comparé tel quel comme identifiant et retiré de la comparaison des valeurs.
# Une virgule de ponctuation peut le suivre (« 2509.24257, ») ; une virgule suivie d'un chiffre, non.
ARXIV = re.compile(r"(?<![\d.,])\d{4}\.\d{4,5}(?!\d|,\d)")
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
# « 0,025 » est une décimale française légitime : un groupe de milliers ne commence jamais par zéro.
MILLIERS_ANGLAIS = re.compile(r"(?<![\d,])[1-9]\d{0,2},\d{3}\b")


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


CODE = re.compile(r"`[^`\n]+`")


def verifier(nom: str) -> list:
    en = (RACINE / "en" / f"{nom}.md").read_text(encoding="utf-8")
    fr_chemin = RACINE / "fr" / f"{nom}.md"
    if not fr_chemin.exists():
        return [f"{nom} : pas encore traduite"]
    return comparer(nom, en, fr_chemin.read_text(encoding="utf-8"))


def comparer(nom: str, en: str, fr: str) -> list:
    """Les écarts mécaniques entre un texte anglais et sa traduction."""
    anomalies: list = []

    # Ce qui est entre accents graves est du code ou un nom de champ : il doit se retrouver tel quel.
    ce, cf = compter(CODE, en), compter(CODE, fr)
    for jeton in sorted(ce):
        if cf.get(jeton, 0) < ce[jeton]:
            anomalies.append(f"{nom} : {jeton} — {ce[jeton]} fois en anglais, {cf.get(jeton, 0)} fois en français")
    # Les ancres internes (#…) suivent les titres, qui sont traduits : seules les autres adresses sont comparées.
    liens_en = [l for l in re.findall(r"\]\(([^)]+)\)", en) if not l.startswith("#")]
    liens_fr = [l for l in re.findall(r"\]\(([^)]+)\)", fr) if not l.startswith("#")]
    if sorted(liens_en) != sorted(liens_fr):
        anomalies.append(f"{nom} : adresses de liens différentes — {len(liens_en)} en anglais, {len(liens_fr)} en français")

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

    # Le code entre accents graves garde l'écriture anglaise : il est déjà comparé tel quel plus haut.
    for reste in sorted(set(MILLIERS_ANGLAIS.findall(CODE.sub(" ", fr)))):
        anomalies.append(
            f"{nom} : « {reste} » garde la virgule de milliers anglaise ; en français elle "
            "se lit comme une décimale. Écrire une espace insécable."
        )

    # Ni le code ni les numéros de version (0.5.0) ne sont des nombres à convertir.
    def sans_colonne_de_renvois(texte: str) -> str:
        """Dans un tableau dont une colonne s'intitule « § », cette colonne ne porte que des numéros de section
        (« 2.1 / 5.2 ») : ce ne sont pas des nombres à convertir, on la vide des deux côtés."""
        lignes, colonne = texte.split("\n"), None
        for i, ligne in enumerate(lignes):
            if not ligne.lstrip().startswith("|"):
                colonne = None
                continue
            cases = ligne.split("|")
            if colonne is None:
                colonne = next((k for k, c in enumerate(cases) if c.strip() == "§"), -1)
            if colonne > 0 and colonne < len(cases) and re.fullmatch(r"[\s\d./,–-]*", cases[colonne]):
                cases[colonne] = " "
                lignes[i] = "|".join(cases)
        return "\n".join(lignes)

    def prose(texte: str) -> str:
        texte = sans_colonne_de_renvois(texte)
        texte = re.sub(r"(?ms)^```.*?^```", " ", texte)                        # blocs de code : gardent l'écriture anglaise
        texte = re.sub(r"\b\d+\.\d+\.\d+\b", " ", CODE.sub(" ", texte))
        texte = ARXIV.sub(" ", texte)                                         # identifiants arXiv
        texte = re.sub(r"\b[A-Za-z]+-\d+(?:\.\d+)+", " ", texte)              # noms de modèle : Llama-3.1-8B
        texte = re.sub(r"§\s*\d+(?:\.\d+)*", " ", texte)                       # renvois : §3.3, §12
        texte = re.sub(r"\bv\d+(?:\.\d+)+", " ", texte)                       # versions : v0.5
        texte = re.sub(r"(?i)\bsection\s+\d+(?:\.\d+)+", " ", texte)          # renvois en toutes lettres : section 9.5
        texte = re.sub(r"(?m)^#+\s*\d+(?:\.\d+)*\.?", " ", texte)             # titres numérotés : ### 1.1
        texte = re.sub(r"\[\d+(?:\.\d+)*\.?(?= )", "[", texte)               # entrées du sommaire : [1.2 Titre](#…)
        texte = re.sub(r"\bR\d+\.\d+[a-z]?\b", " ", texte)                    # règles numérotées : R1.2a, R15.4b
        return re.sub(r"\b[A-Z]\.\d+\b", " ", texte)                          # entrées d'annexe : E.33, F.1

    ve, vf = valeurs(prose(en), True), valeurs(prose(fr), False)
    for valeur in sorted(set(ve) | set(vf)):
        if ve.get(valeur, 0) != vf.get(valeur, 0):
            anomalies.append(
                f"{nom} : la valeur {formater(valeur)} apparaît {ve.get(valeur, 0)} fois en "
                f"anglais et {vf.get(valeur, 0)} fois en français"
            )

    return anomalies


def morceaux() -> int:
    """Contrôler les morceaux de la spécification déjà traduits (morceaux/fr contre morceaux/en)."""
    total, faits = [], 0
    sources = sorted((RACINE / "morceaux" / "en").glob("*.md"))
    for source in sources:
        traduit = RACINE / "morceaux" / "fr" / source.name
        if traduit.exists():
            faits += 1
            total.extend(comparer(f"morceau {source.stem}", source.read_text(encoding="utf-8"), traduit.read_text(encoding="utf-8")))
    for ligne in total:
        print(ligne)
    print(f"\n{faits}/{len(sources)} morceaux traduits, {len(total)} point(s) à regarder.")
    return 1 if total else 0


def main() -> int:
    if "--morceaux" in sys.argv:
        return morceaux()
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
