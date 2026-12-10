#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Préparer la consigne de traduction d'un morceau, pour un achat d'inférence sur le testnet FLOP.

Écrit `<dossier des tâches proposées>/yp-NNN.json`. La consigne contient les règles, les termes du
glossaire qui apparaissent dans le morceau, puis le texte anglais. Rien n'est acheté ici : c'est
l'utilisateur qui dépose ensuite la tâche (`lancer-tache.sh yp-NNN`).

    python3 outils/preparer-tache.py 3 [4 5 …]
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
TACHES = RACINE.parent / "agent-flop" / "taches-proposees"

REGLES = """Tu es traducteur technique. Traduis en français le passage ci-dessous, extrait de la spécification du protocole FLOP (un réseau d'inférence d'IA).

Règles :
- Traduis TOUT le passage, dans l'ordre, sans rien résumer, ajouter ni commenter.
- Garde exactement la mise en forme Markdown : titres (#), listes (-), tableaux (|), gras (**), italique (*), liens [texte](adresse). Ne traduis pas les adresses des liens.
- Ne traduis jamais ce qui est entre accents graves (`comme_ceci`), ni les identifiants du protocole (D-0440, R12.1a, PoI, PoUI, HTLC, HARD, SOFT, TEE, FLOP, G_n, TOPLOC, FCU). Les renvois gardent leur numéro (§12.1 ; « Appendix A » devient « Annexe A »).
- Les mots-clés normatifs en capitales se traduisent toujours ainsi, en capitales : MUST → DOIT, MUST NOT → NE DOIT PAS, SHOULD → DEVRAIT, SHOULD NOT → NE DEVRAIT PAS, MAY → PEUT, SHALL → DOIT, REQUIRED → REQUIS, RECOMMENDED → RECOMMANDÉ, OPTIONAL → FACULTATIF.
- Nombres à la française : virgule décimale et espace pour les milliers (10,000 devient 10 000 ; 2.5% devient 2,5 %). Ne change aucune valeur.
- Français clair et sobre, vouvoiement inutile : style impersonnel d'une norme technique.
- Pas de réflexion préalable, pas d'introduction, pas de conclusion : uniquement la traduction.
{glossaire}
Passage à traduire (entre les deux lignes de tirets) :
----------
{texte}
----------
Fin du passage. Écris maintenant sa traduction française, une seule fois, en commençant par sa première ligne. Ne recopie ni ces règles ni les lignes de tirets. Quand la traduction est finie, écris sur une ligne à part le mot FIN-DE-TRADUCTION puis arrête-toi."""


def termes(morceau: str) -> str:
    """Les lignes du glossaire dont le terme anglais apparaît dans le morceau."""
    bas, lignes = morceau.lower(), []
    for ligne in (RACINE / "GLOSSAIRE.md").read_text(encoding="utf-8").splitlines():
        cases = [c.strip() for c in ligne.strip().strip("|").split("|")]
        if not ligne.startswith("|") or len(cases) < 2 or cases[0] in ("anglais", "---") or set(cases[0]) <= set("- "):
            continue
        cle = re.sub(r"\s*\(.*?\)", "", cases[0]).strip().lower()
        if cle and re.search(r"\b" + re.escape(cle), bas):
            lignes.append(f"- {cases[0]} → {cases[1]}")
    if not lignes:
        return ""
    return "\nTermes imposés (toujours la même traduction) :\n" + "\n".join(lignes) + "\n"


def preparer(numero: int) -> Path:
    morceau = (RACINE / "morceaux" / "en" / f"{numero:03d}.md").read_text(encoding="utf-8").strip()
    consigne = REGLES.format(glossaire=termes(morceau), texte=morceau)
    TACHES.mkdir(parents=True, exist_ok=True)
    fichier = TACHES / f"yp-{numero:03d}.json"
    fichier.write_text(json.dumps({"usage": f"traduction française de la spécification FLOP, morceau {numero:03d}",
                                   "morceau": numero, "consigne": consigne}, ensure_ascii=False, indent=2) + "\n",
                       encoding="utf-8")
    print(f"{fichier.name} : {len(morceau.split())} mots à traduire, consigne de {len(consigne)} caractères")
    return fichier


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    for argument in sys.argv[1:]:
        preparer(int(argument))
