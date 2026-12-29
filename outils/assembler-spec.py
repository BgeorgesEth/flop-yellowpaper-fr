#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Réunir les morceaux déjà relus de la spécification en un document lisible, marqué « en cours ».

Seuls les morceaux comptés comme relus par `outils/avancement.py` y entrent. Chaque morceau est
précédé d'une ligne qui dit d'où vient son premier jet ; les trous sont annoncés, pas cachés.
Les fichiers de `morceaux/` ne sont jamais modifiés.

    python3 outils/assembler-spec.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avancement  # noqa: E402
import mentions  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
FICHE = re.compile(r"^([^*\n|#-][^*\n]*)\*\*(.+)\*\*$")


def ancrer(titre: str) -> str:
    return re.sub(r"[\s]+", "-", re.sub(r"[^\w\s-]", "", titre.lower())).strip("-")


def mettre_en_forme(texte: str) -> str:
    """Adapter un morceau au document suivi, sans en changer un mot."""
    blocs = []
    for bloc in re.split(r"\n\s*\n", texte.strip()):
        lignes = bloc.splitlines()
        # L'en-tête de la page web : « Version**0.5.0** » sur chaque ligne, sans séparateur.
        if len(lignes) > 1 and all(FICHE.match(l) for l in lignes):
            fiche = ["| | |", "| --- | --- |"]
            fiche += [f"| {FICHE.match(l).group(1).strip()} | **{FICHE.match(l).group(2)}** |" for l in lignes]
            bloc = "\n".join(fiche)
        blocs.append(bloc)
    texte = "\n\n".join(blocs)
    # Le titre du document est déjà pris : tout descend d'un cran.
    texte = re.sub(r"^(#{1,5}) ", r"#\1 ", texte, flags=re.MULTILINE)
    # Un lien « /whitepaper/ » pointe vers le site d'origine, pas vers ce dépôt.
    return texte.replace("](/", "](https://flop.finance/")


def origine(m: dict) -> str:
    if m["jet_en_anglais"]:
        return "le mineur payé pour le premier jet a rendu ce passage en anglais ; il a été traduit à la main"
    if not m["a_un_premier_jet"]:
        return "traduit à la main, sans achat"
    return "premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé"


def intervalle(noms: list) -> str:
    if len(noms) == 1:
        return f"Morceau {noms[0]}"
    return f"Morceaux {noms[0]} {'et' if len(noms) == 2 else 'à'} {noms[-1]}"


def main() -> int:
    liste = avancement.morceaux()
    bilan = avancement.bilan(liste)
    corps, trou = [], []

    def fermer_trou():
        if trou:
            corps.append(f"<small>{intervalle(trou)} : pas encore publié"
                         f"{'s' if len(trou) > 1 else ''} (à traduire ou en cours de relecture).</small>")
            trou.clear()

    for m in liste:
        if m["etat"] != "relu":
            trou.append(m["nom"])
            continue
        fermer_trou()
        corps.append(f"<small>Morceau {m['nom']} — {origine(m)}.</small>")
        corps.append(mettre_en_forme(m["fr"]))
    fermer_trou()
    texte = "\n\n".join(corps)

    # Les renvois internes visent des sections qui, pour la plupart, ne sont pas encore
    # traduites : un lien qui ne mène nulle part est retiré, son texte reste.
    ancres = {ancrer(t) for t in re.findall(r"^#{1,6} (.+)$", texte, flags=re.MULTILINE)}
    texte = re.sub(r"\[([^\]]+)\]\(#([^)]+)\)",
                   lambda r: r.group(0) if r.group(2) in ancres else r.group(1), texte)

    document = "\n".join([
        "# Spécification du protocole FLOP — traduction française"
        + ("" if avancement.complet(bilan) else " en cours"),
        "",
        f"> {mentions.BANDEAU} **{'Traduction ' + avancement.MENTION_COMPLET if avancement.complet(bilan) else 'Traduction inachevée'} : {avancement.phrase(bilan)}.** Seuls les "
        "morceaux relus figurent ici, dans l'ordre de l'original ; les passages manquants sont "
        "signalés. Pour la plupart des morceaux, le premier jet est acheté à un mineur du testnet "
        "FLOP, puis contrôlé, relu et corrigé ; les plus courts sont traduits directement. Le détail, "
        "morceau par morceau, est dans `PROVENANCE.md`. Les mentions légales sont en fin de document.",
        "",
        texte,
        "",
        "---",
        "",
        mentions.PIED_SPECIFICATION.replace("non officielle et inachevée", "non officielle, "
                                            + avancement.MENTION_COMPLET)
        if avancement.complet(bilan) else mentions.PIED_SPECIFICATION,
        "",
    ])
    (RACINE / "SPECIFICATION-fr.md").write_text(document, encoding="utf-8")
    print(f"SPECIFICATION-fr.md — {avancement.phrase(bilan)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
