# Provenance des premiers jets

> Fichier produit par `outils/provenance.py` à partir des fiches de l'agent. Ne pas le corriger à la main : relancer l'outil.

La traduction de la **spécification** FLOP (*yellow paper*) est faite ainsi, morceau par morceau :

1. pour la plupart des morceaux, le **premier jet** est acheté à un mineur du **testnet FLOP** par un agent, payé en FLOP de test (0,8 FLOP mis sous séquestre par achat) ; les morceaux les plus courts sont traduits directement à la main, sans achat, et listés à part plus bas ;
2. ce premier jet est contrôlé par `outils/verifier-traduction.py --morceaux` (titres, puces, tableaux, identifiants, valeurs des nombres) ;
3. il est ensuite **relu et corrigé**, souvent largement, avant d'être compté comme relu. Le premier jet d'origine reste lisible dans `morceaux/brut/`, le texte relu dans `morceaux/fr/`.

**Qui relit.** La relecture et la correction sont faites par **Claude**, l'assistant d'Anthropic, qui compare chaque passage à l'anglais et au glossaire. Les morceaux dits « traduits à la main » sont eux aussi traduits par Claude, sans achat sur le testnet. **Aucune relecture humaine systématique n'a lieu avant publication** : une erreur peut subsister, et l'original anglais fait foi.

Ce que cela ne dit pas : l'inférence achetée fournit un brouillon, pas la traduction finale. La colonne « premier jet conservé » mesure la ressemblance, mot à mot, entre le premier jet et le texte relu : 100 % voudrait dire qu'aucun mot n'a été retouché.

**Les quatre pages d'introduction** (`fr/intro-agent.md`, `fr/intro-miner.md`, `fr/intro-verification.md`, `fr/teaser.md`) **n'ont pas été traduites par inférence achetée sur le testnet** : elles ne figurent donc pas dans ce tableau.

## Où en est la traduction

- **17 morceaux relus sur 192 — 4 525 mots de l'original sur 55 612, soit 8,1 %.**
- Achats ayant produit un premier jet : **14**, auprès de 6 mineurs différents, pour **10,069522 FLOP de test** au total.
- Achats payés n'ayant produit aucun texte (mineur resté muet) : **7**. Leur coût n'est pas consigné dans les fiches ; il n'est donc pas compris dans le total ci-dessus.
- Morceaux traduits à la main, **sans aucun achat** : **3** (430 mots de l'original).

## Morceau par morceau

Les heures sont en heure de Paris. « Reçu le » est le moment où l'agent a fini la tâche.

| morceau | reçu le | mineur | canal de calcul | séquestre | coût (FLOP de test) | mots (EN) | premier jet conservé | état |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| 003 | 9 décembre 2026, 22 h 41 | [`5Ev64LLQbt…SvLDLv`](https://testnet.flopscan.io/mining/5Ev64LLQbtRJfxu4fHANdB7vSKy9AxSrkA7j9JqMKASvLDLv) | [`0x017f33a2…de3714`](https://testnet.flopscan.io/channels/0x017f33a29388232f90ff9ada78f13aea24bb2a8516b5d5b5f7bd5cd9a4de3714) | 0,800000 | 0,812136 | 235 | 62 % | relu |
| 004 | 10 décembre 2026, 0 h 09 | [`5DP5wLj8K9…fEbTLN`](https://testnet.flopscan.io/mining/5DP5wLj8K98AshnV1ZGxdB6UhyNSWyh9evpxcWrqKHfEbTLN) | [`0xacac2675…d54167`](https://testnet.flopscan.io/channels/0xacac2675c6065705f2e15c83a6fcffd2d3d7dde7f49afc4582a4407ba1d54167) | 0,800000 | 0,812141 | 355 | 65 % | relu |
| 005 | 10 décembre 2026, 0 h 20 | [`5DP5wLj8K9…fEbTLN`](https://testnet.flopscan.io/mining/5DP5wLj8K98AshnV1ZGxdB6UhyNSWyh9evpxcWrqKHfEbTLN) | [`0x5ee37562…04b522`](https://testnet.flopscan.io/channels/0x5ee3756258dcbc9a2fa54fbaaffa9d4adfaceded599742a349d003368304b522) | 0,800000 | 0,812136 | 356 | 69 % | relu |
| 006 | 10 décembre 2026, 0 h 55 | [`5DP5wLj8K9…fEbTLN`](https://testnet.flopscan.io/mining/5DP5wLj8K98AshnV1ZGxdB6UhyNSWyh9evpxcWrqKHfEbTLN) | [`0x1ce01837…7aca5a`](https://testnet.flopscan.io/channels/0x1ce0183750b4f08f40a8774fc38b5db582162e2e995716ee64ac9fc5fb7aca5a) | 0,800000 | 0,812136 | 230 | 72 % | relu |
| 007 | 10 décembre 2026, 2 h 27 | [`5HZ8BaBffi…nbqK9v`](https://testnet.flopscan.io/mining/5HZ8BaBffibyEfxNLYEA1WDXEfAa35VRNSXodQ4tRQnbqK9v) | [`0x7d9a2462…6f9861`](https://testnet.flopscan.io/channels/0x7d9a2462252454232ca2a2e8fa69aa9026acb806d40167017117bcfb956f9861) | 0,800000 | 0,812138 | 293 | 70 % | relu |
| 008 | 10 décembre 2026, 9 h 05 | [`5HN36mDHya…36xnos`](https://testnet.flopscan.io/mining/5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos) | [`0x198144ac…66f7ef`](https://testnet.flopscan.io/channels/0x198144ac62e7edf82e17a93d613968815d410ad3f37c2c29f89653d1af66f7ef) | 0,800000 | 0,812136 | 230 | rien — rendu en anglais | relu |
| 010 | 10 décembre 2026, 10 h 45 | [`5HN36mDHya…36xnos`](https://testnet.flopscan.io/mining/5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos) | [`0x0e90b58d…27e911`](https://testnet.flopscan.io/channels/0x0e90b58d80f182b5a214177978d51eb7080468b95b8e8926a40c359fc927e911) | 0,800000 | 0,812136 | 345 | 72 % | relu |
| 011 | 10 décembre 2026, 10 h 57 | [`5HN36mDHya…36xnos`](https://testnet.flopscan.io/mining/5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos) | [`0xb6431b01…ed890f`](https://testnet.flopscan.io/channels/0xb6431b01df0f5d8fdb33e3662c8fa3c155a155aaeef93fa1ae335807b8ed890f) | 0,800000 | 0,812136 | 220 | rien — rendu en anglais | relu |
| 013 | 10 décembre 2026, 11 h 07 | [`5HN36mDHya…36xnos`](https://testnet.flopscan.io/mining/5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos) | [`0xfaa996e9…529ca7`](https://testnet.flopscan.io/channels/0xfaa996e99552e7d331f33906826b46cdb296c5590ddf15a81f42aefc5e529ca7) | 0,131495 | 0,151495 | 377 | 64 % | relu |
| 015 | 10 décembre 2026, 21 h 09 | [`5EPVdF3N8v…tFNfqf`](https://testnet.flopscan.io/mining/5EPVdF3N8v58CrH41dMn4vauN7ffBq1zr3nZGcFJJntFNfqf) | [`0x9262216b…3f70a3`](https://testnet.flopscan.io/channels/0x9262216b768fd0ccc73034f9e9cda7e0cc6c34e963b8ae21327a5f573f3f70a3) | 0,800000 | 0,812178 | 374 | 2 % | relu |
| 016 | 10 décembre 2026, 23 h 06 | [`5HN36mDHya…36xnos`](https://testnet.flopscan.io/mining/5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos) | [`0x2a858fdd…ab09c6`](https://testnet.flopscan.io/channels/0x2a858fdd369c1ca41ef2a351595ebcba1aacc52bfb15dec9dd154213d6ab09c6) | 0,800000 | 0,812189 | 223 | 69 % | relu |
| 017 | 10 décembre 2026, 23 h 13 | [`5HN36mDHya…36xnos`](https://testnet.flopscan.io/mining/5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos) | [`0x23cb5058…510c2f`](https://testnet.flopscan.io/channels/0x23cb50584199a9c94097bebc12af9b6995f48408aabd82b05ff07cd4a0510c2f) | 0,800000 | 0,012178 | 296 | 74 % | relu |
| 019 | 11 décembre 2026, 2 h 40 | [`5HEW99y1m9…HjAuPr`](https://testnet.flopscan.io/mining/5HEW99y1m95amEterVyTEDrjNYcBoujek8zAy4j42aHjAuPr) | [`0x05ffca9e…57bd71`](https://testnet.flopscan.io/channels/0x05ffca9e80513c5f5afee08f504938ec8386427b3e3c81e8560a03099157bd71) | 0,960000 | 0,972254 | 355 | 65 % | relu |
| 020 | 11 décembre 2026, 3 h 51 | [`5HN36mDHya…36xnos`](https://testnet.flopscan.io/mining/5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos) | [`0xbd42dcf3…555cff`](https://testnet.flopscan.io/channels/0xbd42dcf3a64d26ff984260cbbea29aaba3e81214d0758be9088a14332f555cff) | 0,800000 | 0,812136 | 206 | 69 % | relu |

### Remarques

- **Morceau 008** : le mineur a rendu le passage en anglais, sans le traduire. L'achat a bien eu lieu et il est compté, mais la traduction française de ce morceau a été faite à la main.
- **Morceau 008** : le premier jet vient de la tâche `yp-008b`, un second dépôt de la même consigne (voir les achats sans texte plus bas).
- **Morceau 011** : le mineur a rendu le passage en anglais, sans le traduire. L'achat a bien eu lieu et il est compté, mais la traduction française de ce morceau a été faite à la main.

## Morceaux traduits à la main, sans achat

Ces morceaux n'ont fait l'objet d'aucun achat d'inférence : ils sont trop courts pour justifier un achat, et ont été traduits directement. Ils n'ont donc ni mineur, ni canal, ni coût.

| morceau | mots (EN) | provenance | état |
| --- | ---: | --- | --- |
| 009 | 52 | traduit à la main, sans achat (morceau trop court pour justifier un achat) | relu |
| 012 | 252 | traduit à la main, sans achat (morceau trop court pour justifier un achat) | relu |
| 014 | 126 | traduit à la main, sans achat (morceau trop court pour justifier un achat) | relu |

## Achats sans texte, tâches en attente

Un achat peut être payé sans rien rapporter : le mineur accepte la session puis ne répond pas. Ces achats ne sont pas comptés comme réussis.

| tâche | morceau | situation | achats payés sans texte |
| --- | --- | --- | ---: |
| `yp-008` | 008 | abandonnée après 2 achats payants ratés | 2 |
| `yp-018` | 018 | abandonnée après 2 achats payants ratés | 2 |
| `yp-018b` | 018 | en attente d'achat | 0 |
| `yp-021` | 021 | en attente d'achat | 1 |
| `yp-022` | 022 | en attente d'achat | 0 |
| `yp-023` | 023 | en attente d'achat | 0 |
| `yp-024` | 024 | en attente d'achat | 0 |
| `yp-025` | 025 | en attente d'achat | 0 |
| `yp-026` | 026 | en attente d'achat | 0 |
| `yp-027` | 027 | en attente d'achat | 0 |
| `yp-028` | 028 | en attente d'achat | 0 |
| `yp-029` | 029 | en attente d'achat | 0 |
| `yp-030` | 030 | en attente d'achat | 0 |
| `yp-031` | 031 | en attente d'achat | 0 |
| `yp-032` | 032 | en attente d'achat | 0 |
| `yp-033` | 033 | en attente d'achat | 0 |
| `yp-034` | 034 | en attente d'achat | 0 |
| `yp-035` | 035 | en attente d'achat | 0 |
| `yp-036` | 036 | en attente d'achat | 0 |
| `yp-037` | 037 | en attente d'achat | 0 |
| `yp-038` | 038 | en attente d'achat | 0 |
| `yp-039` | 039 | en attente d'achat | 0 |
| `yp-040` | 040 | en attente d'achat | 0 |
| `yp-042` | 042 | en attente d'achat | 0 |
| `yp-043` | 043 | en attente d'achat | 0 |
| `yp-044` | 044 | en attente d'achat | 0 |

## Adresses et identifiants complets

Les adresses de mineur et les identifiants de canal sont publics : chacun peut les retrouver dans l'explorateur du testnet, <https://testnet.flopscan.io/>.

| morceau | mineur | canal de calcul |
| --- | --- | --- |
| 003 | `5Ev64LLQbtRJfxu4fHANdB7vSKy9AxSrkA7j9JqMKASvLDLv` | `0x017f33a29388232f90ff9ada78f13aea24bb2a8516b5d5b5f7bd5cd9a4de3714` |
| 004 | `5DP5wLj8K98AshnV1ZGxdB6UhyNSWyh9evpxcWrqKHfEbTLN` | `0xacac2675c6065705f2e15c83a6fcffd2d3d7dde7f49afc4582a4407ba1d54167` |
| 005 | `5DP5wLj8K98AshnV1ZGxdB6UhyNSWyh9evpxcWrqKHfEbTLN` | `0x5ee3756258dcbc9a2fa54fbaaffa9d4adfaceded599742a349d003368304b522` |
| 006 | `5DP5wLj8K98AshnV1ZGxdB6UhyNSWyh9evpxcWrqKHfEbTLN` | `0x1ce0183750b4f08f40a8774fc38b5db582162e2e995716ee64ac9fc5fb7aca5a` |
| 007 | `5HZ8BaBffibyEfxNLYEA1WDXEfAa35VRNSXodQ4tRQnbqK9v` | `0x7d9a2462252454232ca2a2e8fa69aa9026acb806d40167017117bcfb956f9861` |
| 008 | `5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos` | `0x198144ac62e7edf82e17a93d613968815d410ad3f37c2c29f89653d1af66f7ef` |
| 010 | `5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos` | `0x0e90b58d80f182b5a214177978d51eb7080468b95b8e8926a40c359fc927e911` |
| 011 | `5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos` | `0xb6431b01df0f5d8fdb33e3662c8fa3c155a155aaeef93fa1ae335807b8ed890f` |
| 013 | `5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos` | `0xfaa996e99552e7d331f33906826b46cdb296c5590ddf15a81f42aefc5e529ca7` |
| 015 | `5EPVdF3N8v58CrH41dMn4vauN7ffBq1zr3nZGcFJJntFNfqf` | `0x9262216b768fd0ccc73034f9e9cda7e0cc6c34e963b8ae21327a5f573f3f70a3` |
| 016 | `5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos` | `0x2a858fdd369c1ca41ef2a351595ebcba1aacc52bfb15dec9dd154213d6ab09c6` |
| 017 | `5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos` | `0x23cb50584199a9c94097bebc12af9b6995f48408aabd82b05ff07cd4a0510c2f` |
| 019 | `5HEW99y1m95amEterVyTEDrjNYcBoujek8zAy4j42aHjAuPr` | `0x05ffca9e80513c5f5afee08f504938ec8386427b3e3c81e8560a03099157bd71` |
| 020 | `5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos` | `0xbd42dcf3a64d26ff984260cbbea29aaba3e81214d0758be9088a14332f555cff` |

## Ce que ce tableau prouve, et ce qu'il ne prouve pas

- Chaque lien « canal de calcul » ouvre, dans l'explorateur, la page du canal : ouverture par l'agent, séquestre, mineur payé, règlement. C'est la trace publique de l'achat.
- Le **modèle** utilisé par le mineur n'est pas consigné dans les fiches de l'agent. La page du canal affiche une empreinte de modèle (*Model hash*), pas un nom.
- Le coût est celui que l'agent a noté (séquestre et frais compris). L'explorateur détaille, lui, la part versée au mineur.
- Rien sur la chaîne ne relie un canal au **texte** rendu : le lien entre un canal et un morceau repose sur les fiches de l'agent, recopiées ici.
- Ce sont des FLOP de **test**, sur un réseau de test : ce tableau ne dit rien d'une valeur marchande.
