#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Figer la spécification complète (version live) et la découper en morceaux à traduire.

La spécification fait près de 30 000 mots : trop pour une seule passe de traduction. On la fige d'abord
(texte extrait, empreinte SHA-256, date), puis on la découpe en morceaux d'au plus MOTS_MAX mots, sans
jamais couper un paragraphe ; un tableau trop long est coupé entre deux lignes, son en-tête répété.
Chaque morceau reçoit un numéro stable : `morceaux/en/001.md`, traduit dans `morceaux/fr/001.md`.

    python3 outils/decouper-spec.py            # récupérer, figer, découper
    python3 outils/decouper-spec.py --local    # redécouper la source déjà figée, sans réseau
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from html2md import conv  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
URL = "https://flop.finance/intro/yellowpaper/"
NOM = "yellowpaper"
MOTS_MAX = 380
ENTETE_NAV = re.compile(r"\A(?:\[[^\]]*\]\([^)]*\)\n)+\n?", re.MULTILINE)
DATE_REVENDIQUEE = re.compile(r"Updated (\d{4}-\d{2}-\d{2})")

# Depuis octobre 2026, chaque page commence par un menu « Roles ▾ » et finit par un lien « GPU market » :
# c'est de la navigation, pas du texte à traduire.
MENU_ROLES = re.compile(r"\ARoles\s*▾\n\n(?:\[[^\]]*\]\([^)]*\)\n+)+")
LIEN_MARCHE = re.compile(r"^\[GPU market\s*↗\]\([^)]*\)\n", re.MULTILINE)


def sans_navigation(texte: str) -> str:
    return LIEN_MARCHE.sub("", MENU_ROLES.sub("", ENTETE_NAV.sub("", texte)))


def mots(texte: str) -> int:
    return len(texte.split())


def blocs(texte: str) -> list[str]:
    """Paragraphes, titres, listes et tableaux ; un tableau trop long est coupé entre deux lignes."""
    sortie = []
    for bloc in re.split(r"\n{2,}", texte.strip()):
        lignes = bloc.split("\n")
        if mots(bloc) > MOTS_MAX and len(lignes) > 3 and lignes[0].startswith("|") and lignes[1].startswith("|"):
            entete, courant = lignes[:2], []
            for ligne in lignes[2:]:
                if courant and mots("\n".join(entete + courant + [ligne])) > MOTS_MAX:
                    sortie.append("\n".join(entete + courant))
                    courant = []
                courant.append(ligne)
            sortie.append("\n".join(entete + courant))
        elif mots(bloc) > MOTS_MAX and all(ligne.startswith("- ") for ligne in lignes):
            courant = []
            for ligne in lignes:
                if courant and mots("\n".join(courant + [ligne])) > MOTS_MAX:
                    sortie.append("\n".join(courant))
                    courant = []
                courant.append(ligne)
            sortie.append("\n".join(courant))
        else:
            sortie.append(bloc)
    return sortie


def decouper(texte: str) -> list[str]:
    morceaux, courant = [], []
    for bloc in blocs(texte):
        titre = bloc.startswith("#")
        plein = mots("\n\n".join(courant + [bloc])) > MOTS_MAX
        # un titre ouvre un nouveau morceau dès que le morceau courant est déjà à moitié rempli
        if courant and (plein or (titre and mots("\n\n".join(courant)) > MOTS_MAX // 2)):
            morceaux.append("\n\n".join(courant))
            courant = []
        courant.append(bloc)
    if courant:
        morceaux.append("\n\n".join(courant))
    return morceaux


def principal(local: bool) -> int:
    source = RACINE / "en" / f"{NOM}.md"
    if not local:
        requete = urllib.request.Request(URL, headers={"User-Agent": "flop-yellowpaper-fr/1.0 (+traduction)"})
        with urllib.request.urlopen(requete, timeout=60) as reponse:
            brut = reponse.read().decode("utf-8", "replace")
        texte = sans_navigation(conv(brut))
        source.write_text(texte, encoding="utf-8")
        manifeste = RACINE / "SOURCE.json"
        donnees = json.loads(manifeste.read_text()) if manifeste.exists() else {}
        revendiquee = DATE_REVENDIQUEE.search(brut)
        donnees[NOM] = {"url": URL, "sha256_texte": hashlib.sha256(texte.encode("utf-8")).hexdigest(),
                        "date_revendiquee": revendiquee.group(1) if revendiquee else None,
                        "recupere_le": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
        manifeste.write_text(json.dumps(donnees, ensure_ascii=False, indent=2) + "\n")
    texte = source.read_text(encoding="utf-8")
    morceaux = decouper(texte)
    dossier = RACINE / "morceaux" / "en"
    dossier.mkdir(parents=True, exist_ok=True)
    (RACINE / "morceaux" / "fr").mkdir(exist_ok=True)
    for ancien in dossier.glob("*.md"):
        ancien.unlink()
    for numero, morceau in enumerate(morceaux, 1):
        (dossier / f"{numero:03d}.md").write_text(morceau + "\n", encoding="utf-8")
    tailles = [mots(m) for m in morceaux]
    print(f"source : {mots(texte)} mots, {len(texte)} caractères")
    print(f"morceaux : {len(morceaux)} ; mots par morceau : de {min(tailles)} à {max(tailles)}, moyenne {sum(tailles) // len(tailles)}")
    return 0


if __name__ == "__main__":
    parseur = argparse.ArgumentParser()
    parseur.add_argument("--local", action="store_true", help="redécouper la source déjà figée, sans réseau")
    raise SystemExit(principal(parseur.parse_args().local))
