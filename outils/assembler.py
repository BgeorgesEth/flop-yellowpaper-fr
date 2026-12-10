#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Assembler les pages traduites en un seul document suivi.

Les pages sources sont des pages web : leur mise en forme repose sur des cartes et des
encarts qui, mis bout à bout dans un document, donnent des suites de fragments sans verbe.
Ce script les remet en forme — les cartes deviennent un tableau, les étapes numérotées une
liste — sans jamais toucher aux fichiers de `fr/`, qui doivent rester calqués sur
l'anglais pour que le vérificateur puisse les comparer.

    python3 outils/assembler.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mentions  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent

# Ordre de lecture, indépendant de l'ordre du site : ce que c'est, puis qui fait quoi,
# puis ce qui tient l'ensemble.
ORDRE = [
    ("teaser", "Présentation générale"),
    ("intro-agent", "Les agents"),
    ("intro-miner", "Les mineurs"),
    ("intro-verification", "La vérification"),
]

ETAPE = re.compile(r"^(\d{2}) / (.+)$")
LABEL_ORPHELIN = {"Note de protocole", "Chemin d'exécution"}
# Un chiffre-clé d'encadré : « 1 000 × », « 1 700 % », « ~70 % », « 150+ ».
CHIFFRE = re.compile(r"^[~≈]?\d[\d  ,.]*\s*[×%+]?$")
# Une fiche « clé**valeur** » par ligne, comme l'en-tête du teaser.
FICHE = re.compile(r"^([^*\n]+)\*\*(.+)\*\*$")


def ancrer(titre: str) -> str:
    """Même règle que GitHub : minuscules, ponctuation retirée, espaces en tirets. Les
    lettres accentuées sont conservées, pas remplacées par un tiret."""
    return re.sub(r"[\s]+", "-", re.sub(r"[^\w\s-]", "", titre.lower())).strip("-")


def blocs(texte: str) -> list:
    return [b.strip() for b in re.split(r"\n\s*\n", texte) if b.strip()]


def remettre_en_forme(texte: str) -> tuple:
    """Rendre un fichier de `fr/` lisible en continu. Retourne (chapeau, corps)."""
    parts = blocs(texte)
    chapeau = parts.pop(0) if parts and not parts[0].startswith("#") else ""
    # Le pied de page de la page web ne sert à rien dans un document suivi.
    while parts and (parts[-1].startswith("FLOP Network ·") or parts[-1].startswith("Provisoire ·")):
        parts.pop()

    sortie: list = []
    tampon_cartes: list = []

    def vider_cartes():
        if not tampon_cartes:
            return
        # Les encadrés de chiffres vont par deux : le chiffre, puis ce qu'il mesure.
        paires = tampon_cartes[0::2]
        if len(tampon_cartes) % 2 == 0 and all(CHIFFRE.match(c) for c in paires):
            lignes = ["| | |", "| --- | --- |"]
            for chiffre, legende in zip(tampon_cartes[0::2], tampon_cartes[1::2]):
                legende = re.sub(r"\s+", " ", legende).strip()
                lignes.append(f"| **{chiffre}** | {legende} |")
            sortie.append("\n".join(lignes))
            tampon_cartes.clear()
            return
        # Les cartes vont par trois : intitulé, valeur, explication.
        lignes = ["| | |", "| --- | --- |"]
        for i in range(0, len(tampon_cartes) - 2, 3):
            titre, valeur, texte_carte = (
                re.sub(r"\s+", " ", c).strip() for c in tampon_cartes[i:i + 3]
            )
            lignes.append(f"| **{titre}** — `{valeur}` | {texte_carte} |")
        reste = len(tampon_cartes) % 3
        if len(lignes) > 2:
            sortie.append("\n".join(lignes))
        # Un fragment isolé qui ne forme pas un triplet est conservé tel quel plutôt que
        # jeté : mieux vaut une ligne en trop qu'une information perdue sans bruit.
        for orphelin in tampon_cartes[len(tampon_cartes) - reste:] if reste else []:
            sortie.append(orphelin)
        tampon_cartes.clear()

    for bloc in parts:
        if bloc in LABEL_ORPHELIN:
            vider_cartes()
            continue
        if bloc.startswith("#") or bloc.startswith("- ") or bloc.startswith("|"):
            vider_cartes()
            sortie.append(bloc)
            continue
        etape = ETAPE.match(bloc)
        if etape:
            vider_cartes()
            sortie.append(f"**{etape.group(1)} · {etape.group(2)}**")
            continue
        # Un paragraphe court sans ponctuation finale est un intitulé de carte.
        if len(bloc) < 90 and not bloc.endswith((".", ":", "!", "?")) and "\n" not in bloc:
            tampon_cartes.append(bloc)
            continue
        # Un paragraphe long ne rejoint les cartes que s'il complète un triplet (l'explication
        # après l'intitulé et la valeur). Sinon la carte est finie, et le texte qui suit est
        # du texte courant : l'avaler dans le tableau mettrait des pages dans une case.
        if tampon_cartes and len(tampon_cartes) % 3 == 2 \
                and not all(CHIFFRE.match(c) for c in tampon_cartes[0::2]):
            tampon_cartes.append(bloc)
            continue
        vider_cartes()
        lignes = bloc.splitlines()
        if len(lignes) > 1 and all(FICHE.match(l) for l in lignes):
            fiche = ["| | |", "| --- | --- |"]
            fiche += [f"| {FICHE.match(l).group(1).strip()} | **{FICHE.match(l).group(2)}** |" for l in lignes]
            sortie.append("\n".join(fiche))
            continue
        # Un encart : un intitulé court sur sa propre ligne, puis son texte.
        if (len(lignes) > 1 and len(lignes[0]) < 70 and lignes[0][:1].isupper()
                and not lignes[0].endswith((".", ":", "!", "?", ",", ";"))
                and (lignes[1][:1].isupper() or lignes[1].startswith("- "))):
            sortie.append(f"**{lignes[0].strip()}**")
            sortie.append("\n".join(lignes[1:]))
            continue
        sortie.append(bloc)
    vider_cartes()
    # Recoller les puces consécutives : séparées par une ligne vide, elles donnent une
    # liste « lâche » que le rendu espace comme des paragraphes.
    serre: list = []
    for bloc in sortie:
        if bloc.startswith("- ") and serre and serre[-1].startswith("- "):
            serre[-1] += "\n" + bloc
        else:
            serre.append(bloc)
    return chapeau, "\n\n".join(serre)


def main() -> int:
    manifeste = json.loads((RACINE / "SOURCE.json").read_text())
    morceaux = [
        "# FLOP Network — documentation en français",
        "",
        f"> {mentions.BANDEAU} Ce document réunit les quatre pages d'introduction du site "
        "flop.finance ; chaque partie indique la page exacte dont elle est tirée et l'empreinte du "
        "texte traduit. Les [mentions légales](#mentions-légales) sont en fin de document. La "
        "spécification, en cours de traduction, se lit dans `SPECIFICATION-fr.md`.",
        "",
    ]

    sommaire, corps, manquantes = [], [], []
    for nom, titre in ORDRE:
        chemin = RACINE / "fr" / f"{nom}.md"
        if not chemin.exists():
            manquantes.append((nom, titre))
            continue
        chapeau, texte = remettre_en_forme(chemin.read_text(encoding="utf-8"))
        # Le titre de la page est plus parlant que l'étiquette du sommaire : il devient le
        # titre de la partie, et tout le reste descend d'un cran sous lui.
        entete = re.search(r"^# (.+)$", texte, flags=re.MULTILINE)
        titre_partie = entete.group(1) if entete else titre
        texte = re.sub(r"^# .+$", "", texte, count=1, flags=re.MULTILINE)
        texte = re.sub(r"^(#{2,5}) ", r"#\1 ", texte, flags=re.MULTILINE)
        sommaire.append(f"1. [{titre_partie}](#{ancrer(titre_partie)})")
        source = manifeste.get(nom, {})
        corps.append(
            f"## {titre_partie}\n\n"
            # L'italique ne franchit pas un retour à la ligne : le chapeau tient sur une ligne.
            + (f"*{' '.join(chapeau.split())}*\n\n" if chapeau else "")
            + texte.strip()
            + "\n\n<small>Source : "
            + f"[{source.get('url', '?')}]({source.get('url', '#')}) — "
            + f"page datée du {source.get('date_revendiquee', '?')}, "
            + f"relevée le {source.get('recupere_le', '?')[:10]}, "
            + f"empreinte du texte `{source.get('sha256_texte', '?')[:12]}…`</small>"
        )

    if manquantes:
        sommaire += [f"1. ~~{titre}~~ *(pas encore traduite)*" for _, titre in manquantes]

    morceaux += ["## Sommaire", "", *sommaire, "", "---", ""]
    morceaux.append("\n\n---\n\n".join(corps))
    if manquantes:
        morceaux.append(
            "\n---\n\n## Parties à venir\n\n"
            + "\n".join(f"- **{titre}** — `{nom}`" for nom, titre in manquantes)
        )

    morceaux.append("\n---\n\n" + mentions.PIED_INTRODUCTION)

    sortie = RACINE / "FLOP-fr.md"
    sortie.write_text("\n".join(morceaux).rstrip() + "\n", encoding="utf-8")
    mots = len(sortie.read_text().split())
    print(f"{sortie.name} — {len(ORDRE) - len(manquantes)}/{len(ORDRE)} parties, {mots} mots")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
