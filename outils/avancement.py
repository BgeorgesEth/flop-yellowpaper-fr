#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Dire où en est la traduction de la spécification, morceau par morceau.

Un morceau n'est compté comme « relu » que si trois choses sont vraies à la fois :
`morceaux/fr/NNN.md` existe, il n'est plus identique au premier jet rangé dans
`morceaux/brut/NNN.md`, et le vérificateur n'y trouve aucun écart avec l'anglais. La règle
est volontairement sévère : un premier jet rangé mais pas encore relu ne compte pas, et un
premier jet repris sans la moindre retouche ne compterait pas non plus.

Seule exception, nommée ici pour rester visible : les morceaux de `CONFIRMES_SANS_RETOUCHE`.
Ce sont des tableaux d'identifiants, où seul l'en-tête se traduit ; le premier jet y était
déjà juste, la relecture face à l'anglais n'a rien eu à changer. Ils comptent comme relus
tant que le vérificateur n'y trouve aucun écart.

    python3 outils/avancement.py
"""

from __future__ import annotations

import difflib
import importlib.util
import json
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
MOTS_SPEC = None  # calculé à la demande

# Morceaux relus face à l'anglais et laissés identiques au premier jet (relecture du 29 décembre 2026).
CONFIRMES_SANS_RETOUCHE = {"133", "134"}


def _verificateur():
    spec = importlib.util.spec_from_file_location("verif", Path(__file__).with_name("verifier-traduction.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ressemblance(a: str, b: str) -> float:
    """Part des mots communs, dans l'ordre, entre deux textes (0 = rien, 1 = identiques)."""
    return difflib.SequenceMatcher(None, a.split(), b.split(), autojunk=False).ratio()


def morceaux() -> list:
    """Un dictionnaire par morceau de la spécification, dans l'ordre."""
    verif = _verificateur()
    sortie = []
    for source in sorted((RACINE / "morceaux" / "en").glob("*.md")):
        en = source.read_text(encoding="utf-8")
        fr_chemin = RACINE / "morceaux" / "fr" / source.name
        brut_chemin = RACINE / "morceaux" / "brut" / source.name
        fr = fr_chemin.read_text(encoding="utf-8") if fr_chemin.exists() else None
        brut = brut_chemin.read_text(encoding="utf-8") if brut_chemin.exists() else None
        fiche = {"numero": int(source.stem), "nom": source.stem, "mots_en": len(en.split()),
                 "fr": fr, "a_un_premier_jet": brut is not None,
                 "jet_en_anglais": False, "part_conservee": None, "ecarts": 0, "sans_retouche": False}
        if brut is not None:
            # Un mineur rend parfois le passage tel quel, en anglais : ce n'est pas une traduction.
            fiche["jet_en_anglais"] = ressemblance(brut, en) > 0.6
        if fr is None:
            fiche["etat"] = "à traduire"
        else:
            fiche["ecarts"] = len(verif.comparer(source.stem, en, fr))
            identique = brut is not None and fr.strip() == brut.strip()
            if identique and source.stem in CONFIRMES_SANS_RETOUCHE and not fiche["ecarts"]:
                fiche["etat"] = "relu"
                fiche["sans_retouche"] = True
            elif identique:
                fiche["etat"] = "premier jet, pas encore relu"
            elif fiche["ecarts"]:
                fiche["etat"] = "relecture en cours"
            else:
                fiche["etat"] = "relu"
            if brut is not None and not fiche["jet_en_anglais"]:
                fiche["part_conservee"] = ressemblance(brut, fr)
        sortie.append(fiche)
    return sortie


def bilan(liste: list | None = None) -> dict:
    liste = morceaux() if liste is None else liste
    relus = [m for m in liste if m["etat"] == "relu"]
    total_mots = len((RACINE / "en" / "yellowpaper.md").read_text(encoding="utf-8").split())
    # Un tableau coupé en deux morceaux répète son en-tête : la somme des morceaux dépasse
    # un peu le total de la source. On ne dépasse jamais le total.
    mots_relus = min(sum(m["mots_en"] for m in relus), total_mots)
    return {"morceaux": len(liste), "relus": len(relus), "mots": total_mots, "mots_relus": mots_relus,
            "pourcent": 100 * mots_relus / total_mots if total_mots else 0.0}


def complet(b: dict) -> bool:
    """Tous les morceaux sont-ils relus ? Les documents changent alors de mention."""
    return b["morceaux"] > 0 and b["relus"] == b["morceaux"]


# Mention affichée quand tout est relu : dit ce qui a été fait, et ce qui ne l'a pas été.
MENTION_COMPLET = "relue une fois, sans seconde lecture"


def nombre(n: int) -> str:
    """12345 → « 12 345 » (espace insécable)."""
    return f"{n:,}".replace(",", " ")


def phrase(b: dict | None = None) -> str:
    b = bilan() if b is None else b
    pourcent = f"{b['pourcent']:.1f}".replace(".", ",")
    return (f"{b['relus']} morceaux relus sur {b['morceaux']} — {nombre(b['mots_relus'])} mots de "
            f"l'original sur {nombre(b['mots'])}, soit {pourcent} %")


def mettre_a_jour_readme() -> bool:
    """Récrire la ligne du compteur dans README.md, entre ses deux repères."""
    import re
    chemin = RACINE / "README.md"
    texte = chemin.read_text(encoding="utf-8")
    bloc = f"<!-- avancement:debut -->\n**Spécification : {phrase()}.**\n<!-- avancement:fin -->"
    nouveau, n = re.subn(r"<!-- avancement:debut -->.*?<!-- avancement:fin -->", lambda _: bloc,
                         texte, flags=re.DOTALL)
    if n != 1:
        print("README.md : repères du compteur introuvables, fichier laissé tel quel.")
        return False
    if nouveau != texte:
        chemin.write_text(nouveau, encoding="utf-8")
    print(f"README.md — compteur : {phrase()}")
    return True


if __name__ == "__main__":
    import sys
    if "--readme" in sys.argv:
        raise SystemExit(0 if mettre_a_jour_readme() else 1)
    liste = morceaux()
    for m in liste:
        if m["etat"] != "à traduire":
            print(f"morceau {m['nom']} : {m['etat']}")
    print(phrase(bilan(liste)))
    print(json.dumps(bilan(liste), ensure_ascii=False))
