# FLOP en français

Traduction française des documents de FLOP Network, tenue à jour et vérifiable.

**Lire la traduction : [FLOP-fr.md](FLOP-fr.md)** — les quatre pages en un seul document.
Une version autonome, [`FLOP-fr.html`](FLOP-fr.html), se lit hors ligne une fois téléchargée.

Traduction non officielle. En cas de divergence, **l'original anglais fait foi**. Ce dépôt
est externe au dépôt amont, conformément à sa politique de contribution, qui demande que
les traductions vivent chez leur auteur en nommant la source traduite.

## État

| page | mots (EN) | français |
| --- | ---: | --- |
| `intro/agent` | 415 | ✅ traduite |
| `intro/verification` | 1 131 | ✅ traduite |
| `intro/miner` | 959 | ✅ traduite |
| `teaser` | 3 411 | ✅ traduite |
| spécification complète | 28 422 | non entamée |

## Ce que ce dépôt garantit

**La source est figée.** Les pages d'introduction n'ont pas de numéro de commit : elles
changent sans journal ni préavis. Chaque page traduite est donc accompagnée de sa version
anglaise exacte dans `en/`, et [`SOURCE.json`](SOURCE.json) enregistre son URL, sa date de
récupération, la date que la page revendique elle-même, et l'empreinte SHA-256 du texte.

L'empreinte porte sur le texte extrait, pas sur le HTML reçu : deux récupérations à
quelques minutes d'écart donnent deux HTML différents, le CDN réordonnant les déclarations
de polices. Le texte, lui, est stable au bit près.

**Les termes ne dérivent pas.** [`GLOSSAIRE.md`](GLOSSAIRE.md) fixe une traduction unique
par terme, à décider avant de l'employer. Les identifiants du protocole (`HARD`, `PoUI`,
`HTLC`, `G_n`, `D-0440`…) ne sont jamais traduits.

**Les nombres passent à la convention française, et leur valeur est contrôlée.** `10 000`
et `2,5 %`, jamais `10,000` — laissé tel quel, ce dernier se lit « dix » en français, soit
l'erreur d'un facteur mille. La sécurité ne vient donc pas de recopier l'écriture anglaise
mais de comparer les valeurs : le vérificateur extrait les nombres des deux versions, les
convertit et signale tout écart, quelle que soit leur graphie.

**Ce qu'une machine peut vérifier l'est.** `outils/verifier-traduction.py` compare chaque
page à sa source : hiérarchie des titres, nombre de puces et de lignes de tableau,
présence de chaque identifiant, de chaque nombre, et absence de virgule décimale. Le
jugement sur la langue reste humain — c'est précisément pour lui laisser du temps que le
reste est automatisé.

## Deux sources officielles qui divergent

Au 24 septembre 2026, la spécification existe en deux versions qui ne disent pas la même
chose :

| | décision | mots | tableaux | mots normatifs |
| --- | --- | ---: | ---: | ---: |
| [miroir GitHub](https://github.com/flop-labs/yellowpaper) | D-0438, v0.5.0 | 30 439 | 765 | 214 |
| [version live](https://flop.finance/intro/yellowpaper/) | D-0440 | 28 422 | 693 | 225 |

La genèse annoncée diffère également : 3,5 milliards contre 4,4 milliards. Ce dépôt suit
la **version live**, qui est celle qu'un lecteur rencontre, et signalera les écarts en note
plutôt que de les arbitrer.

## Usage

```bash
python3 outils/figer-source.py             # récupérer et figer les sources
python3 outils/figer-source.py --verifier  # dire ce qui a bougé en amont
python3 outils/verifier-traduction.py      # contrôler les traductions
```

## Méthode

Une section par séance, à partir des fichiers de `en/`, en relisant le glossaire d'abord.
La traduction est un abonnement, pas une livraison : une version à moitié à jour est pire
qu'aucune, parce que quelqu'un s'appuiera sur une clause périmée. Lancer
`figer-source.py --verifier` avant chaque séance dit si l'amont a bougé.

## Licence

CC BY 4.0. Le texte original appartient à FLOP Network.
