#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Rendre FLOP-fr.md en une page HTML autonome.

Le rendu est un script, pas une mise en page recopiée à la main : chaque partie traduite
s'ajoute au markdown, on relance, et la page est à jour. C'est la condition pour qu'il
n'existe qu'un seul document à lire.

    python3 outils/assembler.py && python3 outils/rendre-html.py
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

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
            cellules = [c for c in cellules if not all(re.fullmatch(r"-{2,}", x.strip()) for x in c)]
            entete_vide = all(not c for c in cellules[0]) if cellules else False
            rangs = cellules[1:] if entete_vide else cellules
            corps = "".join(
                "<tr>" + "".join(f"<td>{en_ligne(c)}</td>" for c in rang) + "</tr>" for rang in rangs
            )
            sortie.append(f'<div class="tableau"><table><tbody>{corps}</tbody></table></div>')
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


GABARIT = """<title>FLOP en français</title>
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
<header class="entete">
  <p class="eyebrow">Traduction non officielle · en cours</p>
  <h1>FLOP Network — documentation en français</h1>
  <div class="jauge">__JAUGE__</div>
  <p class="etat">__ETAT__</p>
</header>
__CORPS__
<p class="pied">__PIED__</p>
</main>
"""


def main() -> int:
    markdown = (RACINE / "FLOP-fr.md").read_text(encoding="utf-8")
    manifeste = json.loads((RACINE / "SOURCE.json").read_text())
    # Le titre et le bandeau sont déjà dans le gabarit : on ne rend que ce qui suit.
    corps = markdown.split("\n", 1)[1]
    corps = re.sub(r"^> .+$", "", corps, count=1, flags=re.MULTILINE)

    faites = len(list((RACINE / "fr").glob("*.md")))
    total = len(manifeste)
    mots = len((RACINE / "FLOP-fr.md").read_text().split())
    jauge = "".join(
        f'<span class="faite"></span>' if i < faites else "<span></span>" for i in range(total)
    )
    etat = f"{faites} des {total} parties traduites · {mots:,} mots".replace(",", " ")
    pied = (
        "Traduction non officielle. En cas de divergence, l'original anglais fait foi. "
        "Chaque partie nomme sa source, sa date et l'empreinte du texte traduit. "
        "Dépôt : flop-yellowpaper-fr · CC BY 4.0."
    )
    page = (GABARIT.replace("__CORPS__", rendre(corps))
                   .replace("__JAUGE__", jauge)
                   .replace("__ETAT__", etat)
                   .replace("__PIED__", pied))
    (RACINE / "FLOP-fr.html").write_text(page, encoding="utf-8")
    print(f"FLOP-fr.html — {faites}/{total} parties, {mots} mots, {len(page) // 1024} Ko")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
