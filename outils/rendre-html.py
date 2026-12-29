#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Rendre les documents assemblés en pages HTML autonomes, et écrire la page d'accueil.

Le rendu est un script, pas une mise en page recopiée à la main : chaque partie traduite
s'ajoute au markdown, on relance, et les pages sont à jour. Quatre pages sortent d'ici :
`index.html` (l'accueil, celui que GitHub Pages sert), `FLOP-fr.html` (les pages
d'introduction), `SPECIFICATION-fr.html` (les morceaux relus de la spécification, marqués
« en cours ») et `PROVENANCE.html`.

    python3 outils/assembler.py && python3 outils/assembler-spec.py && python3 outils/rendre-html.py
"""

from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avancement  # noqa: E402
import mentions  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent

EN_LIGNE = (
    (re.compile(r"`([^`]+)`"), lambda m: f"<code>{html.escape(m.group(1))}</code>"),
    (re.compile(r"\*\*([^*]+)\*\*"), lambda m: f"<strong>{m.group(1)}</strong>"),
    (re.compile(r"(?<!\*)\*([^*\n]+)\*(?!\*)"), lambda m: f"<em>{m.group(1)}</em>"),
    (re.compile(r"~~([^~]+)~~"), lambda m: f"<del>{m.group(1)}</del>"),
    (re.compile(r"\[([^\]]+)\]\(([^)]+)\)"),
     lambda m: f'<a href="{html.escape(m.group(2), quote=True)}">{m.group(1)}</a>'),
)


def en_ligne(texte: str) -> str:
    # Replier les retours à la ligne d'abord : une citation en italique qui court sur
    # plusieurs lignes doit être reconnue comme telle.
    morceaux, reste = [], html.escape(re.sub(r"[ \t\n\r]+", " ", texte))
    # Le code en ligne est mis de côté d'abord et son contenu n'est plus retouché : un
    # identifiant du protocole ne doit pas se faire manger par la règle de l'italique. Le
    # texte est déjà échappé : l'échapper une seconde fois afficherait « &#x27; ».
    codes: list = []

    def mettre_de_cote(m):
        codes.append(f"<code>{m.group(1)}</code>")
        return f"\x00{len(codes) - 1}\x00"

    reste = re.sub(r"`([^`]+)`", mettre_de_cote, reste)
    for motif, remplacement in EN_LIGNE[1:]:
        reste = motif.sub(remplacement, reste)
    # Une adresse entre chevrons, « <https://…> », est un lien dont le texte est l'adresse.
    reste = re.sub(r"&lt;(https?://[^\s&]+)&gt;", r'<a href="\1">\1</a>', reste)
    reste = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], reste)
    morceaux.append(reste)
    # Replier les retours à la ligne du markdown. On ne touche qu'aux espaces ordinaires :
    # `\s` emporterait aussi l'espace fine insécable placée avant le signe pour-cent.
    return re.sub(r"[ \t\n\r]+", " ", "".join(morceaux)).strip()


def rendre(markdown: str) -> str:
    sortie: list = []
    blocs = re.split(r"\n\s*\n", markdown)
    for bloc in blocs:
        bloc = bloc.strip()
        if not bloc:
            continue
        if bloc == "---":
            continue  # les parties sont déjà séparées par leur titre
        if bloc.startswith("<small>"):
            corps = en_ligne(re.sub(r"</?small>", "", bloc))
            sortie.append(f'<p class="provenance">{corps}</p>')
            continue
        titre = re.match(r"^(#{1,6}) (.+)$", bloc)
        if titre:
            niveau = len(titre.group(1))
            texte = en_ligne(titre.group(2))
            ancre = re.sub(r"[\s]+", "-", re.sub(r"[^\w\s-]", "", titre.group(2).lower())).strip("-")
            sortie.append(f'<h{niveau} id="{ancre}">{texte}</h{niveau}>')
            continue
        if bloc.startswith(">"):
            corps = en_ligne(re.sub(r"^> ?", "", bloc, flags=re.MULTILINE))
            sortie.append(f"<blockquote>{corps}</blockquote>")
            continue
        if bloc.startswith("|"):
            lignes = [l for l in bloc.splitlines() if l.strip().startswith("|")]
            cellules = [[c.strip() for c in l.strip().strip("|").split(" | ")] for l in lignes]
            cellules = [c for c in cellules if not all(re.fullmatch(r":?-{2,}:?", x.strip()) for x in c)]
            entete_vide = all(not c for c in cellules[0]) if cellules else False
            # Une première ligne suivie d'une ligne de tirets est un en-tête de colonnes.
            a_entete = (len(lignes) > 1 and not entete_vide
                        and re.fullmatch(r"[\s|:-]+", lignes[1]) and "-" in lignes[1])
            rangs = cellules[1:] if (entete_vide or a_entete) else cellules
            tete = ""
            if a_entete:
                tete = "<thead><tr>" + "".join(f"<th>{en_ligne(c)}</th>" for c in cellules[0]) + "</tr></thead>"
            corps = "".join(
                "<tr>" + "".join(f"<td>{en_ligne(c)}</td>" for c in rang) + "</tr>" for rang in rangs
            )
            # Un tableau à nombreuses colonnes défile de côté plutôt que de s'écraser.
            classe = "tableau large" if cellules and len(cellules[0]) > 5 else "tableau"
            sortie.append(f'<div class="{classe}"><table>{tete}<tbody>{corps}</tbody></table></div>')
            continue
        if re.match(r"^\s*(?:[-*]|\d+\.) ", bloc):
            ordonnee = bool(re.match(r"^\s*\d+\. ", bloc))
            items = re.split(r"\n(?=\s*(?:[-*]|\d+\.) )", bloc)
            puce = re.compile(r"^\s*(?:[-*]|\d+\.) ")
            corps = "".join("<li>" + en_ligne(puce.sub("", i)) + "</li>" for i in items)
            balise = "ol" if ordonnee else "ul"
            sortie.append(f"<{balise}>{corps}</{balise}>")
            continue
        sortie.append(f"<p>{en_ligne(bloc)}</p>")
    return "\n".join(sortie)


GABARIT = """<!doctype html>
<html lang="fr">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITRE__</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Spectral:ital,wght@0,400;0,600;1,400&family=IBM+Plex+Mono:wght@400;600&display=swap">
<style>
:root {
  --papier: #faf9f6; --encre: #1a1a18; --attenue: #6b6b63; --filet: #e3e1d9;
  --accent: #3f6b4f; --marque: #8a5a2b; --surface: #f3f1ea;
  --serif: Spectral, Georgia, "Times New Roman", serif;
  --mono: "IBM Plex Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    color-scheme: dark;
    --papier: #16171a; --encre: #e9e8e2; --attenue: #9a998f; --filet: #2d2f33;
    --accent: #83b394; --marque: #cb9d63; --surface: #1d1f23;
  }
}
:root[data-theme="dark"] {
  color-scheme: dark;
  --papier: #16171a; --encre: #e9e8e2; --attenue: #9a998f; --filet: #2d2f33;
  --accent: #83b394; --marque: #cb9d63; --surface: #1d1f23;
}
body {
  background: var(--papier); color: var(--encre); font-family: var(--serif);
  font-size: 17px; line-height: 1.62; margin: 0;
}
.feuille { max-width: 40rem; margin: 0 auto; padding-inline: 20px; padding-block: 3rem 5rem; }
.entete { border-bottom: 2px solid var(--encre); padding-bottom: 1.2rem; margin-bottom: 2rem; }
.eyebrow {
  font-family: var(--mono); font-size: .68rem; letter-spacing: .14em;
  text-transform: uppercase; color: var(--attenue); margin: 0 0 .7rem;
}
h1 { font-size: 2.1rem; line-height: 1.15; margin: 0 0 .6rem; font-weight: 600; text-wrap: balance; }
h2 {
  font-size: 1.5rem; line-height: 1.25; font-weight: 600; text-wrap: balance;
  margin: 3.4rem 0 .4rem; padding-top: 1.6rem; border-top: 1px solid var(--filet);
}
h3 { font-size: 1.12rem; font-weight: 600; margin: 2.1rem 0 .3rem; text-wrap: balance; }
h4 {
  font-family: var(--mono); font-size: .76rem; font-weight: 600; letter-spacing: .1em;
  text-transform: uppercase; color: var(--accent); margin: 1.7rem 0 .3rem;
}
p { margin: .85rem 0; }
ul, ol { margin: .85rem 0; padding-left: 1.3rem; }
li { margin: .4rem 0; }
li::marker { color: var(--accent); }
a { color: var(--accent); text-underline-offset: .18em; }
code {
  font-family: var(--mono); font-size: .86em; background: var(--surface);
  padding: .1em .32em; border-radius: 2px;
}
strong { font-weight: 600; }
del { color: var(--attenue); text-decoration-color: var(--marque); }
blockquote {
  margin: 1.6rem 0; padding: .9rem 1.1rem; background: var(--surface);
  border-left: 3px solid var(--marque); font-size: .94rem;
}
blockquote p { margin: 0; }
.tableau { overflow-x: auto; margin: 1.5rem 0; }
table { border-collapse: collapse; width: 100%; font-size: .92rem; }
td { border-top: 1px solid var(--filet); padding: .7rem .8rem .7rem 0; vertical-align: top; }
td:first-child { white-space: nowrap; padding-right: 1.4rem; }
th {
  font-family: var(--mono); font-size: .66rem; font-weight: 600; letter-spacing: .06em;
  text-transform: uppercase; color: var(--attenue); text-align: left;
  padding: .5rem .8rem .5rem 0; vertical-align: bottom;
}
.large table { min-width: 58rem; }
.large td, .large th { white-space: nowrap; }
.nav {
  font-family: var(--mono); font-size: .72rem; line-height: 1.9; margin: 0 0 2rem;
  color: var(--attenue);
}
.nav a { margin-right: 1.1rem; white-space: nowrap; }
.nav a.ici { color: var(--encre); text-decoration: none; font-weight: 600; }
tr:last-child td { border-bottom: 1px solid var(--filet); }
.provenance {
  font-family: var(--mono); font-size: .7rem; line-height: 1.6; color: var(--attenue);
  border-top: 1px solid var(--filet); padding-top: .8rem; margin-top: 2.4rem;
}
.provenance a { color: var(--attenue); }
.jauge { display: flex; gap: 3px; margin: 1rem 0 .5rem; }
.jauge span { height: 5px; flex: 1; background: var(--filet); border-radius: 1px; }
.jauge span.faite { background: var(--accent); }
.etat {
  font-family: var(--mono); font-size: .7rem; letter-spacing: .06em;
  text-transform: uppercase; color: var(--attenue); margin: 0;
}
.pied {
  margin-top: 4rem; padding-top: 1.2rem; border-top: 2px solid var(--encre);
  font-family: var(--mono); font-size: .7rem; color: var(--attenue); line-height: 1.7;
}
@media (max-width: 460px) { body { font-size: 16px; } h1 { font-size: 1.65rem; } }
</style>
<main class="feuille">
<p class="nav">__NAV__</p>
<header class="entete">
  <p class="eyebrow">__SURTITRE__</p>
  <h1>__H1__</h1>
  <div class="jauge">__JAUGE__</div>
  <p class="etat">__ETAT__</p>
</header>
__AVIS__
__CORPS__
<p class="pied">__PIED__</p>
</main>
</html>
"""

# Les pages du site, dans l'ordre du menu. La page d'accueil s'appelle index.html : c'est le
# nom que GitHub Pages sert à l'adresse du site.
PAGES = (
    ("index.html", "Accueil"),
    ("FLOP-fr.html", "Pages d'introduction"),
    ("SPECIFICATION-fr.html", "Spécification (en cours)"),
    ("PROVENANCE.html", "Provenance"),
)


TOUT_RELU = False  # mis à jour par main() : le menu ne dit plus « en cours » quand tout est relu


def menu(ici: str) -> str:
    liens = []
    for nom, titre in PAGES:
        if TOUT_RELU:
            titre = titre.replace(" (en cours)", "")
        classe = ' class="ici"' if nom == ici else ""
        liens.append(f'<a href="{nom}"{classe}>{html.escape(titre)}</a>')
    liens.append(f'<a href="{mentions.DEPOT}">Dépôt GitHub</a>')
    return "".join(liens)


def jauge_part(pourcent: float) -> str:
    """Une barre dont la partie pleine a la largeur exacte de l'avancement."""
    fait = max(0.0, min(100.0, pourcent))
    return f'<span class="faite" style="flex:{fait:.2f}"></span><span style="flex:{100 - fait:.2f}"></span>'


def ecrire(nom: str, markdown: str, surtitre: str, jauge: str, etat: str) -> None:
    """Rendre un document markdown : son titre et son premier encadré vont dans l'en-tête."""
    titre = markdown.split("\n", 1)[0].lstrip("# ").strip()
    corps = markdown.split("\n", 1)[1]
    avis = re.search(r"^> (.+)$", corps, flags=re.MULTILINE)
    corps = re.sub(r"^> .+$", "", corps, count=1, flags=re.MULTILINE)
    page = (GABARIT.replace("__CORPS__", rendre(corps))
                   .replace("__AVIS__", f"<blockquote>{en_ligne(avis.group(1))}</blockquote>" if avis else "")
                   .replace("__TITRE__", html.escape(titre))
                   .replace("__H1__", en_ligne(titre))
                   .replace("__SURTITRE__", html.escape(surtitre))
                   .replace("__NAV__", menu(nom))
                   .replace("__JAUGE__", jauge)
                   .replace("__ETAT__", html.escape(etat))
                   .replace("__PIED__", html.escape(mentions.PIED_COURT)))
    (RACINE / nom).write_text(page, encoding="utf-8")
    print(f"{nom} — {len(page) // 1024} Ko")


def accueil(bilan: dict, introductions: int) -> str:
    """Le texte de la page d'accueil, en markdown, rendu comme le reste."""
    return f"""# FLOP en français

> {mentions.BANDEAU} Ce site réunit une traduction française des documents de FLOP Network. Les [mentions légales](#mentions-légales) sont en bas de page.

## Lire

| | |
| --- | --- |
| **[Pages d'introduction](FLOP-fr.html)** | Présentation générale, agents, mineurs, vérification : {introductions} pages traduites, en un seul document. |
| **[Spécification](SPECIFICATION-fr.html)** — {avancement.MENTION_COMPLET if avancement.complet(bilan) else 'en cours'} | Le *yellow paper*, version 0.5.0. **{avancement.phrase(bilan)}.** Seuls les morceaux relus sont publiés. |
| **[Provenance](PROVENANCE.html)** | Pour chaque morceau acheté : la date, le mineur, le canal de calcul, le coût, et un lien vers l'explorateur du testnet. Les morceaux traduits sans achat y sont listés à part. |

## Comment la spécification est traduite

La spécification fait {avancement.nombre(bilan['mots'])} mots. Elle est figée, puis découpée en {bilan['morceaux']} morceaux numérotés. Pour chaque morceau :

1. pour la plupart des morceaux, le **premier jet** est acheté à un mineur du **testnet FLOP** par un agent, payé en FLOP de test ; les morceaux les plus courts sont traduits directement, sans achat ;
1. ce premier jet est contrôlé par un vérificateur : titres, puces, tableaux, identifiants du protocole, valeurs des nombres ;
1. il est **relu et corrigé**, souvent largement, avant d'être publié.

La relecture et la correction sont faites par **Claude**, l'assistant d'Anthropic, de même que les morceaux traduits sans achat. **Aucune relecture humaine systématique n'a lieu avant publication** : une erreur peut subsister, et l'original anglais fait foi.

L'inférence achetée sur le testnet fournit donc un brouillon, pas la traduction finale. Il arrive qu'un achat ne rapporte rien, ou que le mineur rende le texte en anglais : la page [Provenance](PROVENANCE.html) le dit morceau par morceau. Les premiers jets d'origine restent lisibles dans le dépôt, dossier `morceaux/brut/`.

Les pages d'introduction, elles, **n'ont pas été traduites par inférence achetée sur le testnet**.

## Ce qui est vérifiable

- Chaque page traduite est accompagnée de sa source anglaise exacte et de l'empreinte SHA-256 de ce texte.
- Un glossaire fixe une seule traduction par terme ; les identifiants du protocole ne sont jamais traduits.
- Les nombres sont écrits à la française, et leur valeur est comparée mécaniquement à l'original.
- Le jugement sur la langue reste humain.

Tout est dans le dépôt : <{mentions.DEPOT}>.

{mentions.PIED_SPECIFICATION.replace("## Mentions légales", "## Mentions légales" + chr(10) + chr(10) + "### Spécification (*yellow paper*)")}

### Pages d'introduction et teaser

{mentions.PIED_INTRODUCTION.split(chr(10) + chr(10), 1)[1]}
"""


def main() -> int:
    manifeste = json.loads((RACINE / "SOURCE.json").read_text())
    liste = avancement.morceaux()
    bilan = avancement.bilan(liste)
    etat_spec = avancement.phrase(bilan).replace("—", "·")
    global TOUT_RELU
    TOUT_RELU = avancement.complet(bilan)

    # Les pages d'introduction.
    introductions = len(list((RACINE / "fr").glob("*.md")))
    a_traduire = len([nom for nom in manifeste if nom != "yellowpaper"])
    intro = (RACINE / "FLOP-fr.md").read_text(encoding="utf-8")
    jauge = "".join('<span class="faite"></span>' if i < introductions else "<span></span>"
                    for i in range(a_traduire))
    ecrire("FLOP-fr.html", intro, "Traduction non officielle · pages d'introduction", jauge,
           f"{introductions} des {a_traduire} pages d'introduction traduites · "
           f"{avancement.nombre(len(intro.split()))} mots")

    # La spécification, pour ce qui en est relu.
    spec = RACINE / "SPECIFICATION-fr.md"
    if spec.exists():
        ecrire("SPECIFICATION-fr.html", spec.read_text(encoding="utf-8"),
               "Traduction non officielle · " + (avancement.MENTION_COMPLET if avancement.complet(bilan)
                                                else "en cours, inachevée"), jauge_part(bilan["pourcent"]), etat_spec)

    provenance = RACINE / "PROVENANCE.md"
    if provenance.exists():
        ecrire("PROVENANCE.html", provenance.read_text(encoding="utf-8"),
               "Testnet FLOP · achats d'inférence", jauge_part(bilan["pourcent"]), etat_spec)

    ecrire("index.html", accueil(bilan, introductions), "Traduction non officielle · " + (avancement.MENTION_COMPLET if avancement.complet(bilan) else "en cours"),
           jauge_part(bilan["pourcent"]), "Spécification : " + etat_spec)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
