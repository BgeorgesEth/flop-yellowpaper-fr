# FLOP en français

Traduction française des documents de FLOP Network, tenue à jour et vérifiable.

> **Traduction non officielle**, ni relue ni approuvée par FLOP Labs. En cas de divergence,
> **l'original anglais fait foi**. Texte de la spécification © 2026 FLOP Labs, sous CC BY 4.0 ;
> cette traduction en est une adaptation. Détail : [Licence](#licence) et
> [AVIS-LICENCE.md](AVIS-LICENCE.md).

> **Une traduction faite avec le testnet FLOP.** Pour la plupart des morceaux de la
> spécification, le premier jet est **acheté à un mineur du testnet FLOP** par un agent, en
> FLOP de test, puis contrôlé par un vérificateur, relu et corrigé avant d'être publié ; les
> morceaux les plus courts sont traduits directement, sans achat. Le détail, morceau par
> morceau, est dans [PROVENANCE.md](PROVENANCE.md) : mineur, canal de calcul, lien vers
> l'explorateur du testnet. Les quatre pages d'introduction, elles, n'ont pas été traduites
> ainsi.

<!-- avancement:debut -->
**Spécification : 192 morceaux relus sur 192 — 57 011 mots de l'original sur 57 011, soit 100,0 %.**
<!-- avancement:fin -->

## Lire

| | en ligne | dans le dépôt |
| --- | --- | --- |
| Accueil | [bgeorgeseth.github.io/flop-yellowpaper-fr](https://bgeorgeseth.github.io/flop-yellowpaper-fr/) | ce fichier |
| Les quatre pages d'introduction | [FLOP-fr.html](https://bgeorgeseth.github.io/flop-yellowpaper-fr/FLOP-fr.html) | [FLOP-fr.md](FLOP-fr.md) |
| La spécification — **relue une fois, sans seconde lecture** | [SPECIFICATION-fr.html](https://bgeorgeseth.github.io/flop-yellowpaper-fr/SPECIFICATION-fr.html) | [SPECIFICATION-fr.md](SPECIFICATION-fr.md) |
| La provenance des premiers jets | [PROVENANCE.html](https://bgeorgeseth.github.io/flop-yellowpaper-fr/PROVENANCE.html) | [PROVENANCE.md](PROVENANCE.md) |

Les pages `.html` se lisent aussi hors ligne, une fois le dépôt téléchargé.

## État

Sources figées le 9 décembre 2026. Les quatre pages d'introduction suivent leur version du
5 octobre 2026 ; la spécification, sa version 0.5.0 du 18 novembre 2026.

| page | mots (EN) | français |
| --- | ---: | --- |
| `intro/agent` | 561 | ✅ traduite |
| `intro/verification` | 1 160 | ✅ traduite |
| `intro/miner` | 1 003 | ✅ traduite |
| `teaser` | 3 397 | ✅ traduite |
| spécification complète (*yellow paper*) | 55 486 | ✅ traduite, relue une fois, sans seconde lecture — découpée en 192 morceaux, voir le compteur ci-dessus |

## Comment la spécification est traduite

La spécification fait plus de 55 000 mots. Elle est figée, puis découpée en 192 morceaux
numérotés (`morceaux/en/001.md`…). Pour la plupart des morceaux (les plus courts sont
traduits directement à la main, sans achat, et [PROVENANCE.md](PROVENANCE.md) les liste à part) :

1. **Un premier jet est acheté sur le testnet FLOP.** Un agent ouvre un canal de calcul avec
   un mineur du testnet, met 0,8 FLOP de test sous séquestre et lui envoie la consigne : le
   passage anglais, les termes du glossaire qui y figurent, les règles de mise en forme et la
   convention des nombres. Le texte rendu est rangé tel quel dans `morceaux/brut/`, et n'est
   plus modifié.
2. **Le premier jet est contrôlé par la machine.** `outils/verifier-traduction.py --morceaux`
   compare titres, puces, lignes de tableau, identifiants du protocole et valeurs des nombres
   avec l'anglais.
3. **Il est relu et corrigé**, souvent largement, dans `morceaux/fr/`. Un morceau n'est compté
   et publié que s'il a été retouché et que le vérificateur n'y trouve plus rien.

**Qui relit.** La relecture et la correction sont faites par **Claude**, l'assistant
d'Anthropic, qui compare chaque passage à l'anglais et au [glossaire](GLOSSAIRE.md). Il en va
de même des morceaux dits « traduits à la main » : ils sont traduits par Claude, sans achat
sur le testnet. **Aucune relecture humaine systématique n'a lieu avant publication** : une
erreur peut subsister, et l'original anglais fait foi.

Ce que cette méthode ne dit pas : l'inférence achetée fournit un **brouillon**, pas la
traduction finale. Il arrive qu'un achat ne rapporte aucun texte, ou que le mineur rende le
passage en anglais — le morceau est alors traduit à la main, et
[PROVENANCE.md](PROVENANCE.md) l'écrit tel quel. Ce fichier donne, morceau par morceau, la
date, l'adresse du mineur, l'identifiant du canal, le coût en FLOP de test et la part du
premier jet qui a survécu à la relecture.

Les **pages d'introduction** et le *teaser* n'ont **pas** été traduits par inférence achetée
sur le testnet.

## Ce que ce dépôt garantit

**La source est figée.** Les pages d'introduction n'ont pas de numéro de commit : elles
changent sans journal ni préavis. Chaque page traduite est donc accompagnée de sa version
anglaise exacte dans `en/`, et [`SOURCE.json`](SOURCE.json) enregistre son URL, sa date de
récupération, la date que la page revendique elle-même, et l'empreinte SHA-256 du texte.

L'empreinte porte sur le texte extrait, pas sur le HTML reçu : deux récupérations à
quelques minutes d'écart donnent deux HTML différents, le CDN réordonnant les déclarations
de polices. Le texte, lui, est stable au bit près.

**Une exception, la spécification.** La récupération de la page avait avalé tout ce qui se
trouvait entre un `<` et le `>` suivant (une trentaine de passages, environ 1 500 mots).
Ces passages ont été repris les 10 et 29 décembre 2026 du texte officiel
(`yellowpaper.md` du dépôt `flop-labs/yellowpaper`, v0.5.0), dans 14 morceaux de
`morceaux/en/` et dans `en/yellowpaper.md`. L'empreinte de la spécification dans
`SOURCE.json` est donc celle de la page telle qu'elle a été récupérée, pas celle du fichier
réparé. Un défaut reste connu : la dernière ligne du tableau du morceau 190 est tronquée.

**Les termes ne dérivent pas.** [`GLOSSAIRE.md`](GLOSSAIRE.md) fixe une traduction unique
par terme, à décider avant de l'employer. Les identifiants du protocole (`HARD`, `PoI`,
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

## Quelle source est suivie

Ce dépôt suit la **version en ligne** de la spécification,
[flop.finance/intro/yellowpaper](https://flop.finance/intro/yellowpaper/), qui est celle
qu'un lecteur rencontre. FLOP Labs publie aussi un
[miroir GitHub](https://github.com/flop-labs/yellowpaper), dont la licence couvre le texte.

Contrôle du 10 décembre 2026 : les deux portent la même version, 0.5.0 du 18 novembre 2026.
Sur les 420 paragraphes de plus de douze mots du texte figé (hors tableaux), 405 se
retrouvent mot pour mot dans le miroir ; les quinze autres et les tableaux n'ont pas été
comparés un à un. Tout écart constaté sera signalé en note plutôt qu'arbitré.

Le dépôt amont est un miroir en lecture seule, qui n'accepte pas de *pull request* : cette
traduction vit donc dans un dépôt séparé, en nommant la source traduite.

## Usage

```bash
python3 outils/figer-source.py             # récupérer et figer les pages d'introduction
python3 outils/figer-source.py --verifier  # dire ce qui a bougé en amont
python3 outils/decouper-spec.py            # figer la spécification et la découper en morceaux
python3 outils/preparer-tache.py 3         # préparer la consigne de traduction du morceau 3
python3 outils/recevoir-morceau.py 3 reponse.txt   # ranger le premier jet d'un morceau et le contrôler
python3 outils/verifier-traduction.py      # contrôler les traductions
python3 outils/verifier-traduction.py --morceaux   # contrôler les morceaux de la spécification
python3 outils/avancement.py               # dire où en est la spécification
python3 outils/provenance.py DOSSIER       # récrire PROVENANCE.md à partir des fiches de l'agent
python3 outils/assembler.py                # réunir les pages d'introduction en un seul document
python3 outils/assembler-spec.py           # réunir les morceaux relus de la spécification
python3 outils/rendre-html.py              # produire les pages HTML et la page d'accueil
python3 outils/preparer-envoi.py DOSSIER   # tout ce qui précède à partir de « contrôler », d'un coup
```

## Méthode

Une section par séance, à partir des fichiers de `en/`, en relisant le glossaire d'abord.
La traduction est un abonnement, pas une livraison : une version à moitié à jour est pire
qu'aucune, parce que quelqu'un s'appuiera sur une clause périmée. Lancer
`figer-source.py --verifier` avant chaque séance dit si l'amont a bougé.

## Licence

Traduction et outils : [CC BY 4.0](LICENSE), voir aussi l'[avis en français](AVIS-LICENCE.md).

- **Traduction non officielle.** Elle n'a été ni relue ni approuvée par FLOP Labs. L'original
  anglais fait foi.
- **Spécification.** Le texte original est © 2026 FLOP Labs, publié sous licence CC BY 4.0
  (dépôt [flop-labs/yellowpaper](https://github.com/flop-labs/yellowpaper)). Cette traduction
  en est une adaptation : traduction en français, nombres écrits à la française, découpage en
  morceaux.
- **Marques.** La licence ne donne aucun droit sur les marques et logos de FLOP Labs.
- **Pages d'introduction et *teaser*.** Ils viennent du site flop.finance, qui n'affiche pas
  de licence pour eux : leur texte reste la propriété de ses auteurs. Ils sont traduits et
  cités ici avec leur source, à titre d'information, et seront retirés si leurs auteurs le
  demandent.
