#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Écrire PROVENANCE.md : d'où vient le premier jet de chaque morceau de la spécification.

Le premier jet de chaque morceau est acheté à un mineur du testnet FLOP. L'agent qui achète
garde une fiche par tâche (`yp-NNN.json`). Ce script ne lit dans ces fiches que cinq clés —
`morceau`, `fini`, `fait_le`, `achat`, `echecs_payants` — et rien d'autre : ni la consigne,
ni la réponse. Il croise ces fiches avec l'état des fichiers de `morceaux/`.

    python3 outils/provenance.py CHEMIN/VERS/LE/DOSSIER/DES/FICHES
"""

from __future__ import annotations

import json
import sys
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avancement  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
EXPLORATEUR = "https://testnet.flopscan.io"
PARIS = ZoneInfo("Europe/Paris")
CLES = ("morceau", "fini", "fait_le", "achat", "echecs_payants", "partie", "parties")
MOIS = ("janvier février mars avril mai juin juillet août septembre octobre novembre décembre").split()


def lire_fiches(dossier: Path) -> list:
    fiches = []
    for chemin in sorted(dossier.glob("yp-*.json")):
        donnees = json.loads(chemin.read_text(encoding="utf-8"))
        fiche = {cle: donnees.get(cle) for cle in CLES}
        fiche["tache"] = chemin.stem
        fiches.append(fiche)
    return fiches


def flop(montant: Decimal) -> str:
    """0.812135732460000000 → « 0,812136 »."""
    return f"{montant:.6f}".replace(".", ",")


def date_paris(horodatage: float) -> str:
    d = datetime.fromtimestamp(horodatage, PARIS)
    return f"{d.day} {MOIS[d.month - 1]} {d.year}, {d.hour} h {d.minute:02d}"


def court(identifiant: str) -> str:
    return f"{identifiant[:10]}…{identifiant[-6:]}"


def pourcent(part: float) -> str:
    return f"{round(100 * part)} %"


def rediger(fiches: list) -> str:
    etats = {m["numero"]: m for m in avancement.morceaux()}
    bilan = avancement.bilan(list(etats.values()))
    reussies = [f for f in fiches if f["fini"] == "fait" and f["achat"]]
    abandonnees = [f for f in fiches if str(f["fini"] or "").startswith("abandonnée")]
    en_attente = [f for f in fiches if not f["fini"]]
    total = sum((Decimal(f["achat"]["cout"]) for f in reussies), Decimal(0))
    rates = sum(int(f["echecs_payants"] or 0) for f in fiches)
    mineurs = sorted({f["achat"]["mineur"] for f in reussies})
    achetes = {f["morceau"] for f in reussies}
    # Présents dans morceaux/fr/ sans aucun achat réussi : traduits à la main.
    sans_achat = [m for m in etats.values() if m["etat"] != "à traduire" and m["numero"] not in achetes]

    lignes = [
        "# Provenance des premiers jets",
        "",
        "> Fichier produit par `outils/provenance.py` à partir des fiches de l'agent. Ne pas le "
        "corriger à la main : relancer l'outil.",
        "",
        "La traduction de la **spécification** FLOP (*yellow paper*) est faite ainsi, morceau par morceau :",
        "",
        "1. pour la plupart des morceaux, le **premier jet** est acheté à un mineur du **testnet FLOP** "
        "par un agent, payé en FLOP de test (0,8 FLOP mis sous séquestre par achat) ; les morceaux les "
        "plus courts sont traduits directement à la main, sans achat, et listés à part plus bas ;",
        "2. ce premier jet est contrôlé par `outils/verifier-traduction.py --morceaux` (titres, puces, "
        "tableaux, identifiants, valeurs des nombres) ;",
        "3. il est ensuite **relu et corrigé**, souvent largement, avant d'être compté comme relu. Le "
        "premier jet d'origine reste lisible dans `morceaux/brut/`, le texte relu dans `morceaux/fr/`.",
        "",
        "**Qui relit.** La relecture et la correction sont faites par **Claude**, l'assistant "
        "d'Anthropic, qui compare chaque passage à l'anglais et au glossaire. Les morceaux dits "
        "« traduits à la main » sont eux aussi traduits par Claude, sans achat sur le testnet. "
        "**Aucune relecture humaine systématique n'a lieu avant publication** : une erreur peut "
        "subsister, et l'original anglais fait foi.",
        "",
        "Ce que cela ne dit pas : l'inférence achetée fournit un brouillon, pas la traduction finale. "
        "La colonne « premier jet conservé » mesure la ressemblance, mot à mot, entre le premier jet "
        "et le texte relu : 100 % voudrait dire qu'aucun mot n'a été retouché.",
        "",
        "**Les quatre pages d'introduction** (`fr/intro-agent.md`, `fr/intro-miner.md`, "
        "`fr/intro-verification.md`, `fr/teaser.md`) **n'ont pas été traduites par inférence achetée "
        "sur le testnet** : elles ne figurent donc pas dans ce tableau.",
        "",
        "## Où en est la traduction",
        "",
        f"- **{avancement.phrase(bilan)}.**",
        f"- Achats ayant produit un premier jet : **{len(reussies)}**, auprès de {len(mineurs)} mineurs "
        f"différents, pour **{flop(total)} FLOP de test** au total.",
        f"- Achats payés n'ayant produit aucun texte (mineur resté muet) : **{rates}**. Leur coût n'est "
        "pas consigné dans les fiches ; il n'est donc pas compris dans le total ci-dessus.",
        f"- Morceaux traduits à la main, **sans aucun achat** : **{len(sans_achat)}** "
        f"({avancement.nombre(sum(m['mots_en'] for m in sans_achat))} mots de l'original).",
        "",
        "## Morceau par morceau",
        "",
        "Les heures sont en heure de Paris. « Reçu le » est le moment où l'agent a fini la tâche.",
        "",
        "| morceau | reçu le | mineur | canal de calcul | séquestre | coût (FLOP de test) | mots (EN) | premier jet conservé | état |",
        "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |",
    ]
    notes = []
    for f in sorted(reussies, key=lambda f: (f["morceau"], f["fait_le"])):
        m = etats.get(f["morceau"], {})
        achat = f["achat"]
        if m.get("jet_en_anglais"):
            conserve = "rien — rendu en anglais"
            notes.append(
                f"- **Morceau {f['morceau']:03d}** : le mineur a rendu le passage en anglais, sans le "
                "traduire. L'achat a bien eu lieu et il est compté, mais la traduction française de ce "
                "morceau a été faite à la main.")
        elif m.get("part_conservee") is not None:
            conserve = pourcent(m["part_conservee"])
        else:
            conserve = "—"
        if f.get("partie"):
            notes.append(
                f"- **Morceau {f['morceau']:03d}** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche "
                f"`{f['tache']}` en est la partie {f['partie']} sur {f.get('parties')}. Le coût du morceau est la "
                "somme de ses lignes.")
        elif f["tache"] != f"yp-{f['morceau']:03d}":
            notes.append(
                f"- **Morceau {f['morceau']:03d}** : le premier jet vient de la tâche `{f['tache']}`, "
                "un second dépôt de la même consigne (voir les achats sans texte plus bas).")
        lignes.append(
            f"| {f['morceau']:03d} | {date_paris(f['fait_le'])} "
            f"| [`{court(achat['mineur'])}`]({EXPLORATEUR}/mining/{achat['mineur']}) "
            f"| [`{court(achat['canal'])}`]({EXPLORATEUR}/channels/{achat['canal']}) "
            f"| {flop(Decimal(achat['sequestre']))} | {flop(Decimal(achat['cout']))} "
            f"| {avancement.nombre(m.get('mots_en', 0))} | {conserve} | {m.get('etat', '?')} |")
    lignes += ["", "### Remarques", ""] + (notes or ["Aucune."])

    lignes += [
        "",
        "## Morceaux traduits à la main, sans achat",
        "",
        "Ces morceaux n'ont fait l'objet d'aucun achat d'inférence : ils sont trop courts pour "
        "justifier un achat, et ont été traduits directement. Ils n'ont donc ni mineur, ni canal, ni coût.",
        "",
        "| morceau | mots (EN) | provenance | état |",
        "| --- | ---: | --- | --- |",
    ]
    for m in sans_achat:
        lignes.append(f"| {m['nom']} | {avancement.nombre(m['mots_en'])} "
                      f"| traduit à la main, sans achat (morceau trop court pour justifier un achat) | {m['etat']} |")
    if not sans_achat:
        lignes.append("| — | — | aucun | — |")

    lignes += [
        "",
        "## Achats sans texte, tâches en attente",
        "",
        "Un achat peut être payé sans rien rapporter : le mineur accepte la session puis ne répond pas. "
        "Ces achats ne sont pas comptés comme réussis.",
        "",
        "| tâche | morceau | situation | achats payés sans texte |",
        "| --- | --- | --- | ---: |",
    ]
    for f in abandonnees:
        lignes.append(f"| `{f['tache']}` | {f['morceau']:03d} | {f['fini']} | {int(f['echecs_payants'] or 0)} |")
    for f in en_attente:
        lignes.append(f"| `{f['tache']}` | {f['morceau']:03d} | en attente d'achat | {int(f['echecs_payants'] or 0)} |")
    if not abandonnees and not en_attente:
        lignes.append("| — | — | aucune | 0 |")

    lignes += [
        "",
        "## Adresses et identifiants complets",
        "",
        "Les adresses de mineur et les identifiants de canal sont publics : chacun peut les retrouver "
        f"dans l'explorateur du testnet, <{EXPLORATEUR}/>.",
        "",
        "| morceau | mineur | canal de calcul |",
        "| --- | --- | --- |",
    ]
    for f in sorted(reussies, key=lambda f: (f["morceau"], f["fait_le"])):
        lignes.append(f"| {f['morceau']:03d} | `{f['achat']['mineur']}` | `{f['achat']['canal']}` |")

    lignes += [
        "",
        "## Ce que ce tableau prouve, et ce qu'il ne prouve pas",
        "",
        "- Chaque lien « canal de calcul » ouvre, dans l'explorateur, la page du canal : ouverture par "
        "l'agent, séquestre, mineur payé, règlement. C'est la trace publique de l'achat.",
        "- Le **modèle** utilisé par le mineur n'est pas consigné dans les fiches de l'agent. La page du "
        "canal affiche une empreinte de modèle (*Model hash*), pas un nom.",
        "- Le coût est celui que l'agent a noté (séquestre et frais compris). L'explorateur détaille, "
        "lui, la part versée au mineur.",
        "- Rien sur la chaîne ne relie un canal au **texte** rendu : le lien entre un canal et un "
        "morceau repose sur les fiches de l'agent, recopiées ici.",
        "- Ce sont des FLOP de **test**, sur un réseau de test : ce tableau ne dit rien d'une valeur "
        "marchande.",
        "",
    ]
    return "\n".join(lignes)


def principal(arguments: list) -> int:
    if len(arguments) != 1:
        print(__doc__)
        return 2
    dossier = Path(arguments[0]).expanduser()
    fiches = lire_fiches(dossier)
    if not fiches:
        print(f"Aucune fiche yp-*.json dans {dossier} : PROVENANCE.md n'est pas touché.")
        return 1
    (RACINE / "PROVENANCE.md").write_text(rediger(fiches), encoding="utf-8")
    reussies = [f for f in fiches if f["fini"] == "fait" and f["achat"]]
    print(f"PROVENANCE.md — {len(fiches)} fiches lues, {len(reussies)} achats ayant produit un premier jet")
    return 0


if __name__ == "__main__":
    raise SystemExit(principal(sys.argv[1:]))
