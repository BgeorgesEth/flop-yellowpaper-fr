#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Ranger d'un coup toutes les réponses de mineurs arrivées, et lister ce qui reste à relire.

Lit les fiches de tâche `yp-*.json` terminées (« fini » : « fait ») du dossier donné, sans rien y changer,
et range chaque réponse pas encore reçue avec `recevoir-morceau.py` (premier jet dans `morceaux/brut/`,
copie à relire dans `morceaux/fr/`). Puis affiche les morceaux à relire : ceux dont le fichier
`morceaux/fr/NNN.md` est encore identique au premier jet, ou garde des écarts avec l'anglais.
Rien n'est acheté, rien n'est publié.

    python3 outils/recevoir-tout.py ~/Documents/Technocore-preuves/taches
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent


def outil(nom: str):
    spec = importlib.util.spec_from_file_location(nom.replace("-", "_"), Path(__file__).with_name(nom + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def principal(taches: Path) -> int:
    recevoir, avancement = outil("recevoir-morceau"), outil("avancement")
    recus = 0
    en_parties: dict = {}
    for fiche in sorted(taches.glob("yp-*.json")):
        try:
            d = json.loads(fiche.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(d.get("partie"), int) and isinstance(d.get("morceau"), int):
            # Morceau acheté en plusieurs parties (12/12/2026, outils/parties.py) : rangé plus bas, d'un bloc,
            # quand TOUTES ses parties sont arrivées.
            en_parties.setdefault(d["morceau"], {})[d["partie"]] = (d, fiche)
            continue
        numero, reponse = d.get("morceau"), fiche.with_name(str(d.get("reponse") or fiche.stem + ".reponse.txt")).name
        reponse = taches / reponse                      # jamais un chemin hors du dossier des tâches
        if d.get("fini") != "fait" or not isinstance(numero, int) or not reponse.is_file():
            continue
        if not (RACINE / "morceaux" / "en" / f"{numero:03d}.md").exists():
            continue
        if (RACINE / "morceaux" / "brut" / f"{numero:03d}.md").exists():
            continue                                    # déjà reçu : on n'écrase jamais un premier jet
        recevoir.principal(numero, reponse)
        recus += 1
    decoupe = outil("parties")
    for numero, recues in sorted(en_parties.items()):
        attendues = next(iter(recues.values()))[0].get("parties")
        if (RACINE / "morceaux" / "brut" / f"{numero:03d}.md").exists() or not (RACINE / "morceaux" / "en" / f"{numero:03d}.md").exists():
            continue
        textes, manquantes = [], []
        for k in range(1, int(attendues or 0) + 1):
            d, fiche = recues.get(k, ({}, None))
            reponse = taches / fiche.with_name(str(d.get("reponse") or fiche.stem + ".reponse.txt")).name if fiche else None
            if d.get("fini") != "fait" or reponse is None or not reponse.is_file():
                manquantes.append(k)
            else:
                textes.append(recevoir.premier_jet(reponse.read_text(encoding="utf-8")))
        if manquantes or not attendues:
            print(f"morceau {numero:03d} : {len(recues) - len([k for k in manquantes if k in recues])} partie(s) reçue(s) sur {attendues}, "
                  f"il manque {', '.join(map(str, manquantes))} — pas encore rangé")
            continue
        recevoir.ranger(numero, decoupe.recoller(textes, [recues[k][0] for k in range(1, attendues + 1)]))
        recus += 1
    a_relire = [m for m in avancement.morceaux() if m["etat"] in ("premier jet, pas encore relu", "relecture en cours")]
    print(f"\n{recus} réponse(s) rangée(s). {len(a_relire)} morceau(x) à relire.")
    for m in a_relire:
        print(f"À RELIRE {m['nom']} : {m['mots_en']} mots, {m['etat']}, {m['ecarts']} écart(s)"
              + (", PREMIER JET RESTÉ EN ANGLAIS (à traduire entièrement)" if m["jet_en_anglais"] else ""))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    raise SystemExit(principal(Path(sys.argv[1]).expanduser()))
