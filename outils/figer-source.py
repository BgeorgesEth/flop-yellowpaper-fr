#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Figer les pages sources en markdown, avec leur empreinte et leur date.

Les pages d'introduction de flop.finance n'ont pas de numéro de commit : elles changent
sans prévenir et sans journal. Une traduction qui ne dit pas *quoi* elle traduit n'est
pas vérifiable. On enregistre donc, pour chaque page, l'URL, la date de récupération et
une empreinte SHA-256.

L'empreinte porte sur le texte extrait, pas sur le HTML reçu. Mesuré le 24/09/2026 : deux
récupérations à quelques minutes d'intervalle donnent deux HTML différents, parce que le
CDN réordonne les déclarations `@font-face` du `<head>`. Le texte, lui, est identique au
bit près. Une empreinte du HTML brut signalerait donc un changement à chaque exécution et
ne vaudrait rien comme repère.

    python3 outils/figer-source.py            # récupérer et figer
    python3 outils/figer-source.py --verifier  # signaler ce qui a bougé depuis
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
BASE = "https://flop.finance"
PAGES = {
    "intro-agent": "/intro/agent/",
    "intro-verification": "/intro/verification/",
    "intro-miner": "/intro/miner/",
    "teaser": "/teaser/",
}
ENTETE_NAV = re.compile(r"\A(?:\[[^\]]*\]\([^)]*\)\n)+\n?", re.MULTILINE)
# Le pied de page porte « Draft · Updated AAAA-MM-JJ » : la seule date que la page
# revendique elle-même. Plus parlante qu'une empreinte dans un message de commit.
DATE_REVENDIQUEE = re.compile(r"Updated (\d{4}-\d{2}-\d{2})")

# Depuis octobre 2026, chaque page commence par un menu « Roles ▾ » et finit par un lien « GPU market » :
# c'est de la navigation, pas du texte à traduire.
MENU_ROLES = re.compile(r"\ARoles\s*▾\n\n(?:\[[^\]]*\]\([^)]*\)\n+)+")
LIEN_MARCHE = re.compile(r"^\[GPU market\s*↗\]\([^)]*\)\n", re.MULTILINE)


def sans_navigation(texte: str) -> str:
    return LIEN_MARCHE.sub("", MENU_ROLES.sub("", ENTETE_NAV.sub("", texte)))


def recuperer(chemin: str) -> bytes:
    requete = urllib.request.Request(
        BASE + chemin, headers={"User-Agent": "flop-yellowpaper-fr/1.0 (+traduction)"}
    )
    with urllib.request.urlopen(requete, timeout=40) as reponse:
        return reponse.read()


def figer(verifier_seulement: bool) -> int:
    manifeste_chemin = RACINE / "SOURCE.json"
    ancien = json.loads(manifeste_chemin.read_text()) if manifeste_chemin.exists() else {}
    nouveau, bouge = {}, []

    for nom, chemin in PAGES.items():
        brut = recuperer(chemin).decode("utf-8", "replace")
        texte = sans_navigation(conv(brut))
        empreinte = hashlib.sha256(texte.encode("utf-8")).hexdigest()
        precedent = ancien.get(nom, {})
        if precedent.get("sha256_texte") and precedent["sha256_texte"] != empreinte:
            bouge.append(nom)
        revendiquee = DATE_REVENDIQUEE.search(brut)
        nouveau[nom] = {
            "url": BASE + chemin,
            "sha256_texte": empreinte,
            "date_revendiquee": revendiquee.group(1) if revendiquee else None,
            "recupere_le": (
                precedent.get("recupere_le")
                if precedent.get("sha256_texte") == empreinte
                else datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            ),
        }
        if not verifier_seulement:
            (RACINE / "en" / f"{nom}.md").write_text(texte, encoding="utf-8")

    if verifier_seulement:
        for nom in bouge:
            print(f"A CHANGÉ : {nom} — {nouveau[nom]['url']}")
        if not bouge:
            print("Aucune page source n'a changé depuis le dernier figeage.")
        return 1 if bouge else 0

    manifeste_chemin.write_text(json.dumps(nouveau, ensure_ascii=False, indent=2) + "\n")
    for nom in nouveau:
        marque = " (a changé)" if nom in bouge else ""
        print(f"{nom:<22} {nouveau[nom]['sha256_texte'][:16]}…{marque}")
    return 0


if __name__ == "__main__":
    parseur = argparse.ArgumentParser()
    parseur.add_argument("--verifier", action="store_true",
                         help="ne rien réécrire ; dire seulement ce qui a bougé")
    raise SystemExit(figer(parseur.parse_args().verifier))
