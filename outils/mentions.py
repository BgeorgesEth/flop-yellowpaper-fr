#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Les mentions légales, écrites une seule fois et reprises par tous les documents produits.

Elles doivent dire la même chose partout — README, documents assemblés, pages HTML. Le texte
de référence reste `AVIS-LICENCE.md` ; ce module n'en est que la forme courte.
"""

DEPOT = "https://github.com/BgeorgesEth/flop-yellowpaper-fr"
AMONT = "https://github.com/flop-labs/yellowpaper"
LICENCE = "https://creativecommons.org/licenses/by/4.0/deed.fr"

# En tête de chaque document.
BANDEAU = (
    "**Traduction non officielle**, ni relue ni approuvée par FLOP Labs. En cas de divergence, "
    "**l'original anglais fait foi**."
)

# Pied des documents qui contiennent les pages d'introduction et le teaser.
PIED_INTRODUCTION = f"""## Mentions légales

- **Traduction non officielle.** Elle n'a été ni relue ni approuvée par FLOP Labs. En cas de divergence, l'original anglais fait foi.
- **Texte d'origine.** Ces quatre pages viennent du site [flop.finance](https://flop.finance), qui n'affiche pas de licence pour elles : leur texte reste la propriété de ses auteurs. Elles sont traduites et citées ici avec leur source, à titre d'information. Si leurs auteurs le demandent, elles seront retirées.
- **Traduction.** Le travail de traduction est proposé sous licence [CC BY 4.0]({LICENCE}) ; cette licence ne peut rien accorder sur le texte d'origine.
- **Méthode.** Ces quatre pages n'ont pas été traduites par inférence achetée sur le testnet FLOP : cette méthode ne concerne que la spécification.
- **Marques.** Aucun droit n'est donné sur les marques, les logos et l'identité visuelle de FLOP Labs.
- Dépôt de la traduction : <{DEPOT}>."""

# Pied des documents qui contiennent la spécification.
PIED_SPECIFICATION = f"""## Mentions légales

- **Traduction non officielle et inachevée.** Elle n'a été ni relue ni approuvée par FLOP Labs. En cas de divergence, l'original anglais fait foi.
- **Texte d'origine.** FLOP Labs, « FLOP Network Yellow Paper », 0.5.0 (draft), 2026 — © 2026 FLOP Labs, publié sous licence [CC BY 4.0]({LICENCE}) dans le dépôt <{AMONT}>.
- **Modifications.** Ce document est une adaptation : le texte est traduit en français, les nombres sont écrits à la française, et le texte est découpé en morceaux numérotés. Le texte traduit est celui de la version en ligne, <https://flop.finance/intro/yellowpaper/>, même version 0.5.0.
- **Traduction.** Proposée sous la même licence, [CC BY 4.0]({LICENCE}). Méthode et provenance de chaque morceau : `PROVENANCE.md`.
- **Marques.** La licence ne donne aucun droit sur les marques, les logos et l'identité visuelle de FLOP Labs.
- Dépôt de la traduction : <{DEPOT}>."""

# Une ligne, pour le pied des pages HTML.
PIED_COURT = (
    "Traduction non officielle, ni relue ni approuvée par FLOP Labs ; l'original anglais fait foi. "
    "Spécification : © 2026 FLOP Labs, CC BY 4.0 (github.com/flop-labs/yellowpaper) ; cette "
    "traduction en est une adaptation, sous CC BY 4.0. Pages d'introduction et teaser : tirés de "
    "flop.finance, sans licence affichée, cités avec leur source. Aucun droit sur les marques et "
    "logos de FLOP Labs."
)
