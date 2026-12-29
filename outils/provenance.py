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


def lire_chapitres(dossier: Path) -> list:
    """Fiches `chap-*-q*.json` (un canal pour plusieurs morceaux, depuis le 24/12/2026). On n'y lit que le
    chapitre, le numéro et le rôle de la question, l'état, la date, l'achat, et dans `blocs` le seul numéro de
    morceau : ni la consigne, ni le contexte, ni la réponse."""
    fiches = []
    for chemin in sorted(dossier.glob("chap-*-q*.json")):
        d = json.loads(chemin.read_text(encoding="utf-8"))
        achat = d.get("achat") or {}
        fiches.append({
            "tache": chemin.stem, "chapitre": d.get("chapitre"), "question": d.get("question"), "role": d.get("role"),
            "fini": d.get("fini"), "fait_le": d.get("fait_le"), "echecs_payants": d.get("echecs_payants"),
            "achat": {c: achat.get(c) for c in ("cout", "sequestre", "canal", "mineur")} if achat else None,
            # Le canal a-t-il aussi servi à autre chose que la traduction ? (noms des tâches du groupe seulement)
            "partage": any(not str(n).startswith("chap-") for n in achat.get("groupe") or []),
            "morceaux": sorted({b["morceau"] for b in d.get("blocs") or [] if isinstance(b.get("morceau"), int)}),
        })
    return fiches


def section_chapitres(chapitres: list, etats: dict) -> tuple[list, set]:
    """Les lignes de la section « achetés par chapitre », et les numéros de morceaux concernés."""
    faites = [f for f in chapitres if f["fini"] == "fait" and f["achat"] and f["achat"].get("canal")]
    par_morceau: dict = {}
    for f in faites:
        if f["role"] == "traduction":
            for n in f["morceaux"]:
                par_morceau.setdefault(n, []).append(f)
    if not par_morceau:
        return [], set()
    canaux: dict = {}
    for f in faites:
        c = canaux.setdefault(f["achat"]["canal"], {"mineur": f["achat"]["mineur"], "sequestre": f["achat"]["sequestre"],
                                                   "cout": Decimal(0), "chapitres": set(), "questions": 0, "partage": False})
        c["cout"] += Decimal(f["achat"]["cout"] or 0)
        c["chapitres"].add(f["chapitre"])
        c["questions"] += 1
        c["partage"] = c["partage"] or f["partage"]
    total = sum((c["cout"] for c in canaux.values()), Decimal(0))
    rates = sum(int(f["echecs_payants"] or 0) for f in chapitres)
    lignes = [
        "",
        "## Morceaux achetés par chapitre",
        "",
        "Depuis le 24 décembre 2026, l'agent n'achète plus un morceau par canal : il ouvre **un canal de calcul "
        "pour un chapitre entier** (plusieurs morceaux qui se suivent), donne le texte anglais une fois, puis demande "
        "la traduction passage par passage, un tableau de contrôle et une correction. Un morceau long est donc "
        "traduit en plusieurs questions, parfois sur deux canaux quand le premier s'est fermé en route.",
        "",
        f"- Canaux ouverts pour ces chapitres : **{len(canaux)}**, auprès de "
        f"{len({c['mineur'] for c in canaux.values()})} mineurs différents.",
        f"- Coût noté dans les fiches de ces chapitres : **{flop(total)} FLOP de test**. Le coût d'un canal est noté "
        "une seule fois, sur la première tâche du canal ; quand cette tâche n'est pas une tâche de traduction, il "
        "n'apparaît pas ici (« non noté ici » dans le tableau des canaux). Ce total est donc un minimum, et il ne se "
        "répartit pas morceau par morceau.",
        f"- Achats payés n'ayant produit aucun texte, d'après ces fiches : **{rates}**.",
        "",
        "| morceau | reçu le | mineur | canal de calcul | mots (EN) | premier jet conservé | état |",
        "| --- | --- | --- | --- | ---: | ---: | --- |",
    ]
    for n in sorted(par_morceau):
        m = etats.get(n, {})
        siens = par_morceau[n]
        vus: dict = {}
        for f in siens:
            vus.setdefault(f["achat"]["canal"], f["achat"]["mineur"])
        if m.get("etat", "à traduire") == "à traduire":
            conserve, etat = "—", "premier jet incomplet (une réponse coupée), pas encore rangé"
        elif not m.get("a_un_premier_jet"):
            conserve = "rien — premier jet incomplet (une réponse coupée), non utilisé"
            etat = f"{m['etat']} (traduit à la main)"
        else:
            conserve = "rien — rendu en anglais" if m.get("jet_en_anglais") else (
                pourcent(m["part_conservee"]) if m.get("part_conservee") is not None else "—")
            etat = m["etat"] + (", sans retouche" if m.get("sans_retouche") else "")
        lignes.append(
            f"| {n:03d} | {date_paris(max(f['fait_le'] for f in siens))} "
            f"| {' ; '.join(f'[`{court(x)}`]({EXPLORATEUR}/mining/{x})' for x in dict.fromkeys(vus.values()))} "
            f"| {' ; '.join(f'[`{court(x)}`]({EXPLORATEUR}/channels/{x})' for x in vus)} "
            f"| {avancement.nombre(m.get('mots_en', 0))} | {conserve} | {etat} |")
    lignes += [
        "",
        "### Canaux de ces chapitres",
        "",
        "« Partagé » : le même canal a aussi servi à des tâches qui ne sont pas de la traduction (glossaires, "
        "résumés) ; son coût couvre alors plus que la traduction.",
        "",
        "| canal de calcul | mineur | chapitres | questions de traduction, de contrôle et de correction | séquestre | coût noté (FLOP de test) | partagé |",
        "| --- | --- | --- | ---: | ---: | ---: | --- |",
    ]
    for canal, c in canaux.items():
        lignes.append(
            f"| `{canal}` | `{c['mineur']}` | {', '.join(x.removeprefix('chap-') for x in sorted(c['chapitres']))} "
            f"| {c['questions']} | {flop(Decimal(c['sequestre'] or 0))} "
            f"| {flop(c['cout']) if c['cout'] else 'non noté ici'} | {'oui' if c['partage'] else 'non'} |")
    return lignes, set(par_morceau)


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


def rediger(fiches: list, chapitres: list = ()) -> str:
    etats = {m["numero"]: m for m in avancement.morceaux()}
    lignes_chapitres, par_chapitre = section_chapitres(list(chapitres), etats)
    bilan = avancement.bilan(list(etats.values()))
    reussies = [f for f in fiches if f["fini"] == "fait" and f["achat"]]
    abandonnees = [f for f in fiches if str(f["fini"] or "").startswith("abandonnée")]
    en_attente = [f for f in fiches if not f["fini"]]
    total = sum((Decimal(f["achat"]["cout"]) for f in reussies), Decimal(0))
    rates = sum(int(f["echecs_payants"] or 0) for f in fiches)
    mineurs = sorted({f["achat"]["mineur"] for f in reussies})
    achetes = {f["morceau"] for f in reussies} | par_chapitre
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
        "et le texte relu : 100 % voudrait dire qu'aucun mot n'a été retouché. C'est le cas de deux "
        "morceaux, 133 et 134 : ce sont des tableaux d'identifiants, où seul l'en-tête se traduit ; "
        "le premier jet y était déjà juste, et la relecture face à l'anglais n'a rien eu à changer. "
        "Ils sont comptés comme relus et marqués « relu, sans retouche ».",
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
        elif m and m.get("etat") != "à traduire" and not m.get("a_un_premier_jet"):
            conserve = "rien — parties manquantes, non utilisé"
            notes.append(
                f"- **Morceau {f['morceau']:03d}** : toutes les parties achetées ne sont pas arrivées ; le premier jet, "
                "incomplet, n'a pas été utilisé et le morceau a été traduit à la main.")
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
            f"| {avancement.nombre(m.get('mots_en', 0))} | {conserve} | {m.get('etat', '?') + (', sans retouche' if m.get('sans_retouche') else '')} |")
    lignes += ["", "### Remarques", ""] + (notes or ["Aucune."])
    lignes += lignes_chapitres

    lignes += [
        "",
        "## Morceaux traduits à la main, sans achat",
        "",
        "Ces morceaux n'ont fait l'objet d'aucun achat d'inférence réussi et ont été traduits directement : "
        "les uns sont trop courts pour justifier un achat ; les autres sont les derniers morceaux isolés, "
        "restés sans premier jet à la fin des achats, pour lesquels ouvrir un canal chacun aurait coûté "
        "plus que le travail rendu (décision du 29 décembre 2026). Ils n'ont donc ni mineur, ni canal, ni coût.",
        "",
        "| morceau | mots (EN) | provenance | état |",
        "| --- | ---: | --- | --- |",
    ]
    for m in sans_achat:
        lignes.append(f"| {m['nom']} | {avancement.nombre(m['mots_en'])} "
                      f"| traduit à la main, sans achat ({'morceau trop court pour justifier un achat' if m['mots_en'] < 150 else 'morceau isolé, non acheté'}) | {m['etat']} |")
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
    chapitres = lire_chapitres(dossier)
    (RACINE / "PROVENANCE.md").write_text(rediger(fiches, chapitres), encoding="utf-8")
    reussies = [f for f in fiches if f["fini"] == "fait" and f["achat"]]
    print(f"PROVENANCE.md — {len(fiches)} fiches lues, {len(reussies)} achats ayant produit un premier jet ; "
          f"{len(chapitres)} fiches de chapitre lues")
    return 0


if __name__ == "__main__":
    raise SystemExit(principal(sys.argv[1:]))
