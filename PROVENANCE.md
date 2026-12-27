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

- **52 morceaux relus sur 192 — 14 848 mots de l'original sur 55 612, soit 26,7 %.**
- Achats ayant produit un premier jet : **107**, auprès de 32 mineurs différents, pour **153,881125 FLOP de test** au total.
- Achats payés n'ayant produit aucun texte (mineur resté muet) : **56**. Leur coût n'est pas consigné dans les fiches ; il n'est donc pas compris dans le total ci-dessus.
- Morceaux traduits à la main, **sans aucun achat** : **4** (801 mots de l'original).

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
| 018 | 13 décembre 2026, 2 h 26 | [`5CqwxoNQYa…sJheWW`](https://testnet.flopscan.io/mining/5CqwxoNQYar5qdnanSKp889jAWtcu6DPxf1eVfd29psJheWW) | [`0x4bda18df…2af4cc`](https://testnet.flopscan.io/channels/0x4bda18df3272d6c7dae0abc97468ec21e68f22de7d576aa90501e90cbb2af4cc) | 5,000000 | 5,126212 | 361 | 37 % | relu |
| 018 | 13 décembre 2026, 4 h 51 | [`5G6SaGsNyh…PsCSqJ`](https://testnet.flopscan.io/mining/5G6SaGsNyhPjoRNAHAFTDrg1xkgtsn8Nifs9cYvUrZPsCSqJ) | [`0x12cc17d3…ad670f`](https://testnet.flopscan.io/channels/0x12cc17d3c44d9608de26ff1fda497c4e6325277a38d331a7f0c10593e3ad670f) | 2,480000 | 2,544819 | 361 | 37 % | relu |
| 018 | 13 décembre 2026, 6 h 00 | [`5DvKP6D9HQ…1XA6GY`](https://testnet.flopscan.io/mining/5DvKP6D9HQs41ixz74mqNcQJ4X3L9BcuzWU8qj6Pco1XA6GY) | [`0x747de5f8…dbf521`](https://testnet.flopscan.io/channels/0x747de5f8aad8c72f51b0e5d5c14202a3aa03b63996eb02218790822280dbf521) | 1,000000 | 0,000000 | 361 | 37 % | relu |
| 018 | 13 décembre 2026, 8 h 42 | [`5G6SaGsNyh…PsCSqJ`](https://testnet.flopscan.io/mining/5G6SaGsNyhPjoRNAHAFTDrg1xkgtsn8Nifs9cYvUrZPsCSqJ) | [`0x0af4611a…2bba8a`](https://testnet.flopscan.io/channels/0x0af4611a722400a730f9fcba35b39a9bf821278f7261ef8768d30f357b2bba8a) | 0,800000 | 0,879787 | 361 | 37 % | relu |
| 019 | 11 décembre 2026, 2 h 40 | [`5HEW99y1m9…HjAuPr`](https://testnet.flopscan.io/mining/5HEW99y1m95amEterVyTEDrjNYcBoujek8zAy4j42aHjAuPr) | [`0x05ffca9e…57bd71`](https://testnet.flopscan.io/channels/0x05ffca9e80513c5f5afee08f504938ec8386427b3e3c81e8560a03099157bd71) | 0,960000 | 0,972254 | 355 | 65 % | relu |
| 020 | 11 décembre 2026, 3 h 51 | [`5HN36mDHya…36xnos`](https://testnet.flopscan.io/mining/5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos) | [`0xbd42dcf3…555cff`](https://testnet.flopscan.io/channels/0xbd42dcf3a64d26ff984260cbbea29aaba3e81214d0758be9088a14332f555cff) | 0,800000 | 0,812136 | 206 | 69 % | relu |
| 021 | 13 décembre 2026, 11 h 09 | [`5HZ8JKhqhS…gFxvBx`](https://testnet.flopscan.io/mining/5HZ8JKhqhSWy4NPdvvsuKt46CwxXDR3c4FW55HUqnpgFxvBx) | [`0x098b75ce…c717fc`](https://testnet.flopscan.io/channels/0x098b75cefd2dbc902b8d525ba159a742a8c146b75b5ddd515047081e0ac717fc) | 1,480000 | 1,574458 | 191 | 43 % | relu |
| 021 | 13 décembre 2026, 12 h 54 | [`5GuJqfgtHC…tBw4tA`](https://testnet.flopscan.io/mining/5GuJqfgtHCUfX96cnqs1hXyiF4R7MEb1njjARJ6vuLtBw4tA) | [`0x9bc9910e…45d480`](https://testnet.flopscan.io/channels/0x9bc9910eb6b9d5cc6025c2d90f729d581b4bdab55d9c9627eb2f9123c045d480) | 1,250000 | 1,353491 | 191 | 43 % | relu |
| 022 | 13 décembre 2026, 14 h 31 | [`5EbvK4Gnua…DjC6i2`](https://testnet.flopscan.io/mining/5EbvK4GnuaNBanDTZPAr9WCvXh6y8JfYQ2r6vqMomVDjC6i2) | [`0x79fd40f6…24bbcd`](https://testnet.flopscan.io/channels/0x79fd40f69468650fd94e67854a750f9e970762df65c29094f2165b8aa424bbcd) | 1,316924 | 1,476076 | 331 | 73 % | relu |
| 022 | 13 décembre 2026, 23 h 17 | [`5GuJqfgtHC…tBw4tA`](https://testnet.flopscan.io/mining/5GuJqfgtHCUfX96cnqs1hXyiF4R7MEb1njjARJ6vuLtBw4tA) | [`0x1267c73e…18eae3`](https://testnet.flopscan.io/channels/0x1267c73e8f528dad2dd2857994f7e4cb4eecb81a599326b9c7fab896a118eae3) | 1,250000 | 2,006507 | 331 | 73 % | relu |
| 022 | 13 décembre 2026, 23 h 33 | [`5GEwW3FcEZ…rj6LjZ`](https://testnet.flopscan.io/mining/5GEwW3FcEZYsoXdx5wq9qxG9UGq422bSxgDpGDZ6RJrj6LjZ) | [`0x74e665f6…aebf8b`](https://testnet.flopscan.io/channels/0x74e665f6f4637188ce6f06f454932eebe693ee9dc9388e5bc417098609aebf8b) | 1,000000 | 1,677473 | 331 | 73 % | relu |
| 024 | 13 décembre 2026, 23 h 48 | [`5DUMd7dzwk…QCxuEz`](https://testnet.flopscan.io/mining/5DUMd7dzwk8327tPx6TpXc2xJuLvbkLzMbfE17qxKhQCxuEz) | [`0x20a5af6f…35ad37`](https://testnet.flopscan.io/channels/0x20a5af6f35d040354f70dda509085b0f8c52d9b12ddb2304eb145cea3135ad37) | 1,250000 | 1,900900 | 343 | 33 % | relu |
| 024 | 13 décembre 2026, 23 h 54 | [`5GuJqfgtHC…tBw4tA`](https://testnet.flopscan.io/mining/5GuJqfgtHCUfX96cnqs1hXyiF4R7MEb1njjARJ6vuLtBw4tA) | [`0x96dec4ac…019d3c`](https://testnet.flopscan.io/channels/0x96dec4acf3d9488a3e20ec6386791eb211b8037192041651e95c48d561019d3c) | 1,250000 | 1,885166 | 343 | 33 % | relu |
| 024 | 14 décembre 2026, 0 h 18 | [`5EbvK4Gnua…DjC6i2`](https://testnet.flopscan.io/mining/5EbvK4GnuaNBanDTZPAr9WCvXh6y8JfYQ2r6vqMomVDjC6i2) | [`0x665f4358…d03396`](https://testnet.flopscan.io/channels/0x665f4358169c0b4ee4b211e0268cc57723e58830d813901121534fa227d03396) | 1,250000 | 1,852349 | 343 | 33 % | relu |
| 025 | 12 décembre 2026, 9 h 09 | [`5H1SzfwDx2…RiNdLY`](https://testnet.flopscan.io/mining/5H1SzfwDx2dnY6FmcAq5U3ENg6hE33uoVbWjXU79gsRiNdLY) | [`0x93e5ead2…a598cf`](https://testnet.flopscan.io/channels/0x93e5ead2bae7021a9468654aac535a4cc7a58109b674054ac842e0d200a598cf) | 0,890000 | 1,107526 | 380 | 65 % | relu |
| 026 | 12 décembre 2026, 13 h 02 | [`5DJRKDKxWG…mTmZK5`](https://testnet.flopscan.io/mining/5DJRKDKxWGR1ZAHZAsSyBuR7HbZZUFgyz51PhVq9kPmTmZK5) | [`0x79711032…059862`](https://testnet.flopscan.io/channels/0x797110327b9831059130efb690188f829c9af241a1573031c55fe87cbe059862) | 1,480000 | 2,058049 | 170 | 68 % | relu |
| 027 | 14 décembre 2026, 0 h 36 | [`5HJxdxY2r2…oNQBCa`](https://testnet.flopscan.io/mining/5HJxdxY2r2CYkVn7rQY25V4znQYpvyYyt8sqMgg7N5oNQBCa) | [`0xb56fd874…39541c`](https://testnet.flopscan.io/channels/0xb56fd874ae83a934d412b62a44b07a26c17285f0f14468406962aa485439541c) | 1,250000 | 1,838480 | 328 | 42 % | relu |
| 027 | 14 décembre 2026, 3 h 46 | [`5DUMd7dzwk…QCxuEz`](https://testnet.flopscan.io/mining/5DUMd7dzwk8327tPx6TpXc2xJuLvbkLzMbfE17qxKhQCxuEz) | [`0x146d755c…965208`](https://testnet.flopscan.io/channels/0x146d755c2f05df4515ff39ba738f8b3d0812b1274175c81ab424dac9ff965208) | 1,250000 | 1,766551 | 328 | 42 % | relu |
| 027 | 14 décembre 2026, 5 h 13 | [`5DvKP6D9HQ…1XA6GY`](https://testnet.flopscan.io/mining/5DvKP6D9HQs41ixz74mqNcQJ4X3L9BcuzWU8qj6Pco1XA6GY) | [`0xeb173e7e…f425a4`](https://testnet.flopscan.io/channels/0xeb173e7e3782fcffbf5e5302d2916c78b34243550fca913324f73b8eeaf425a4) | 1,250000 | 1,606718 | 328 | 42 % | relu |
| 028 | 14 décembre 2026, 7 h 46 | [`5CFkhTMJdi…rujX2c`](https://testnet.flopscan.io/mining/5CFkhTMJdiremUbJdLHWS3EViCAcB9ggo8ajNe4ng2rujX2c) | [`0x65ea347e…f1a3fa`](https://testnet.flopscan.io/channels/0x65ea347e1c476beb22ce8f9c714a4bb22a00b5a905da19e0ef2ced8f27f1a3fa) | 1,191277 | 1,971737 | 212 | 21 % | relu |
| 028 | 14 décembre 2026, 12 h 19 | [`5HJxdxY2r2…oNQBCa`](https://testnet.flopscan.io/mining/5HJxdxY2r2CYkVn7rQY25V4znQYpvyYyt8sqMgg7N5oNQBCa) | [`0x1a89f953…6ac771`](https://testnet.flopscan.io/channels/0x1a89f953448e7258c979cd45c8d866e24665f0f5499ac5dfb88c6785d96ac771) | 1,250000 | 2,316820 | 212 | 21 % | relu |
| 028 | 15 décembre 2026, 3 h 28 | [`5GFDCKnc8h…S7VPX1`](https://testnet.flopscan.io/mining/5GFDCKnc8hsPiy99pvwK9okvGTUHTXypprY5TPZfhpS7VPX1) | [`0x33f54a52…05e1e5`](https://testnet.flopscan.io/channels/0x33f54a52877f9b5608240b921fa2d74bd96e35d99a27c749da9c61657205e1e5) | 1,250000 | 2,163483 | 212 | 21 % | relu |
| 029 | 15 décembre 2026, 3 h 35 | [`5GFDCKnc8h…S7VPX1`](https://testnet.flopscan.io/mining/5GFDCKnc8hsPiy99pvwK9okvGTUHTXypprY5TPZfhpS7VPX1) | [`0xc99873cf…c56017`](https://testnet.flopscan.io/channels/0xc99873cfd0e11649a857209d05afa20ead585596f8e9401302cb9cdf8bc56017) | 1,250000 | 2,134132 | 238 | rien — rendu en anglais | relu |
| 029 | 15 décembre 2026, 3 h 45 | [`5GFDCKnc8h…S7VPX1`](https://testnet.flopscan.io/mining/5GFDCKnc8hsPiy99pvwK9okvGTUHTXypprY5TPZfhpS7VPX1) | [`0x912cd6a8…99fb95`](https://testnet.flopscan.io/channels/0x912cd6a887f6ac83d01ddde2a04f2d426716046e13748d10331ee21ad399fb95) | 1,250000 | 2,081972 | 238 | rien — rendu en anglais | relu |
| 029 | 15 décembre 2026, 3 h 52 | [`5GFDCKnc8h…S7VPX1`](https://testnet.flopscan.io/mining/5GFDCKnc8hsPiy99pvwK9okvGTUHTXypprY5TPZfhpS7VPX1) | [`0x1159a3e3…ece4c2`](https://testnet.flopscan.io/channels/0x1159a3e31ebc6cd804174e7460e9de57a92b9d0d0f33e0aecc8d564f8cece4c2) | 1,250000 | 2,094078 | 238 | rien — rendu en anglais | relu |
| 030 | 16 décembre 2026, 10 h 42 | [`5DUMd7dzwk…QCxuEz`](https://testnet.flopscan.io/mining/5DUMd7dzwk8327tPx6TpXc2xJuLvbkLzMbfE17qxKhQCxuEz) | [`0x9b8ec09c…6a88e5`](https://testnet.flopscan.io/channels/0x9b8ec09c6b24c3442b827b09e21f561e2cda75958b99db4dc1079c33246a88e5) | 4,586955 | 5,747618 | 305 | 51 % | relu |
| 030 | 16 décembre 2026, 22 h 54 | [`5H1SzfwDx2…RiNdLY`](https://testnet.flopscan.io/mining/5H1SzfwDx2dnY6FmcAq5U3ENg6hE33uoVbWjXU79gsRiNdLY) | [`0xfd995cfd…12505e`](https://testnet.flopscan.io/channels/0xfd995cfda285f9795605942de8a9922bd47a728cfa7ff18515c28dcde912505e) | 0,486013 | 0,566710 | 305 | 51 % | relu |
| 030 | 17 décembre 2026, 0 h 16 | [`5FgWgg1joY…3Sqrqa`](https://testnet.flopscan.io/mining/5FgWgg1joYdPqYuK8CsetwkQ9ymVyYuQ7A4nsbYiXS3Sqrqa) | [`0xe9f5b01d…8bbbf9`](https://testnet.flopscan.io/channels/0xe9f5b01d359c283aa8bb56ea552d3eafe40cb2f3f76cf2a5b92f94b4448bbbf9) | 1,250000 | 1,280199 | 305 | 51 % | relu |
| 030 | 17 décembre 2026, 0 h 27 | [`5Da2G4RfWw…vW7iKp`](https://testnet.flopscan.io/mining/5Da2G4RfWwodXzgTrNQZcPBfxYfvmrv9dXTeD7nLj9vW7iKp) | [`0x9fc00691…dddfa8`](https://testnet.flopscan.io/channels/0x9fc00691bf96156eb5a961babc9ff6e2cd84f7496d8074b189ef49291bdddfa8) | 1,422333 | 1,448072 | 305 | 51 % | relu |
| 031 | 17 décembre 2026, 0 h 32 | [`5CFkhTMJdi…rujX2c`](https://testnet.flopscan.io/mining/5CFkhTMJdiremUbJdLHWS3EViCAcB9ggo8ajNe4ng2rujX2c) | [`0xaea93feb…62697b`](https://testnet.flopscan.io/channels/0xaea93febcb2ee1f878cafd707ea18ec06502bb0e6f36c53c32970e6e7c62697b) | 1,000000 | 1,024700 | 202 | 18 % | relu |
| 031 | 17 décembre 2026, 9 h 20 | [`5CFkhTMJdi…rujX2c`](https://testnet.flopscan.io/mining/5CFkhTMJdiremUbJdLHWS3EViCAcB9ggo8ajNe4ng2rujX2c) | [`0x5776412a…11fb7e`](https://testnet.flopscan.io/channels/0x5776412a9f742a036d8680e02c22e492abeb8d3d2f0db7649b9ee918ae11fb7e) | 1,250000 | 2,059247 | 202 | 18 % | relu |
| 032 | 20 décembre 2026, 22 h 42 | [`5H65o72L5j…5iLcCj`](https://testnet.flopscan.io/mining/5H65o72L5jSBe7BquVPbU2WQjm86EdmtsXhYJqxEGK5iLcCj) | [`0x4db4ead0…53fb4a`](https://testnet.flopscan.io/channels/0x4db4ead0db9ecd7cff9317fd33260562b0dd4be5394b170999cdcfa46453fb4a) | 4,000000 | 5,161851 | 288 | 68 % | relu |
| 032 | 20 décembre 2026, 22 h 42 | [`5H65o72L5j…5iLcCj`](https://testnet.flopscan.io/mining/5H65o72L5jSBe7BquVPbU2WQjm86EdmtsXhYJqxEGK5iLcCj) | [`0x4db4ead0…53fb4a`](https://testnet.flopscan.io/channels/0x4db4ead0db9ecd7cff9317fd33260562b0dd4be5394b170999cdcfa46453fb4a) | 4,000000 | 0,000000 | 288 | 68 % | relu |
| 032 | 20 décembre 2026, 22 h 42 | [`5H65o72L5j…5iLcCj`](https://testnet.flopscan.io/mining/5H65o72L5jSBe7BquVPbU2WQjm86EdmtsXhYJqxEGK5iLcCj) | [`0x4db4ead0…53fb4a`](https://testnet.flopscan.io/channels/0x4db4ead0db9ecd7cff9317fd33260562b0dd4be5394b170999cdcfa46453fb4a) | 4,000000 | 0,000000 | 288 | 68 % | relu |
| 033 | 20 décembre 2026, 22 h 42 | [`5H65o72L5j…5iLcCj`](https://testnet.flopscan.io/mining/5H65o72L5jSBe7BquVPbU2WQjm86EdmtsXhYJqxEGK5iLcCj) | [`0x4db4ead0…53fb4a`](https://testnet.flopscan.io/channels/0x4db4ead0db9ecd7cff9317fd33260562b0dd4be5394b170999cdcfa46453fb4a) | 4,000000 | 0,000000 | 359 | 66 % | relu |
| 033 | 20 décembre 2026, 22 h 42 | [`5H65o72L5j…5iLcCj`](https://testnet.flopscan.io/mining/5H65o72L5jSBe7BquVPbU2WQjm86EdmtsXhYJqxEGK5iLcCj) | [`0x4db4ead0…53fb4a`](https://testnet.flopscan.io/channels/0x4db4ead0db9ecd7cff9317fd33260562b0dd4be5394b170999cdcfa46453fb4a) | 4,000000 | 0,000000 | 359 | 66 % | relu |
| 033 | 20 décembre 2026, 23 h 46 | [`5CAgdKDcY9…p1GG9c`](https://testnet.flopscan.io/mining/5CAgdKDcY94BU2ffXKohqmDQmKP3azywAPtNqQMQbCp1GG9c) | [`0x0ac6428e…e4d265`](https://testnet.flopscan.io/channels/0x0ac6428e9bca2b9369bd3a14591e34013c00b441d11eb59814774caf30e4d265) | 7,100000 | 8,261851 | 359 | 66 % | relu |
| 033 | 20 décembre 2026, 23 h 46 | [`5CAgdKDcY9…p1GG9c`](https://testnet.flopscan.io/mining/5CAgdKDcY94BU2ffXKohqmDQmKP3azywAPtNqQMQbCp1GG9c) | [`0x0ac6428e…e4d265`](https://testnet.flopscan.io/channels/0x0ac6428e9bca2b9369bd3a14591e34013c00b441d11eb59814774caf30e4d265) | 7,100000 | 0,000000 | 359 | 66 % | relu |
| 034 | 20 décembre 2026, 23 h 46 | [`5CAgdKDcY9…p1GG9c`](https://testnet.flopscan.io/mining/5CAgdKDcY94BU2ffXKohqmDQmKP3azywAPtNqQMQbCp1GG9c) | [`0x0ac6428e…e4d265`](https://testnet.flopscan.io/channels/0x0ac6428e9bca2b9369bd3a14591e34013c00b441d11eb59814774caf30e4d265) | 7,100000 | 0,000000 | 336 | 59 % | relu |
| 034 | 20 décembre 2026, 23 h 46 | [`5CAgdKDcY9…p1GG9c`](https://testnet.flopscan.io/mining/5CAgdKDcY94BU2ffXKohqmDQmKP3azywAPtNqQMQbCp1GG9c) | [`0x0ac6428e…e4d265`](https://testnet.flopscan.io/channels/0x0ac6428e9bca2b9369bd3a14591e34013c00b441d11eb59814774caf30e4d265) | 7,100000 | 0,000000 | 336 | 59 % | relu |
| 034 | 20 décembre 2026, 23 h 46 | [`5CAgdKDcY9…p1GG9c`](https://testnet.flopscan.io/mining/5CAgdKDcY94BU2ffXKohqmDQmKP3azywAPtNqQMQbCp1GG9c) | [`0x0ac6428e…e4d265`](https://testnet.flopscan.io/channels/0x0ac6428e9bca2b9369bd3a14591e34013c00b441d11eb59814774caf30e4d265) | 7,100000 | 0,000000 | 336 | 59 % | relu |
| 035 | 20 décembre 2026, 23 h 46 | [`5CAgdKDcY9…p1GG9c`](https://testnet.flopscan.io/mining/5CAgdKDcY94BU2ffXKohqmDQmKP3azywAPtNqQMQbCp1GG9c) | [`0x0ac6428e…e4d265`](https://testnet.flopscan.io/channels/0x0ac6428e9bca2b9369bd3a14591e34013c00b441d11eb59814774caf30e4d265) | 7,100000 | 0,000000 | 211 | 63 % | relu |
| 035 | 21 décembre 2026, 16 h 02 | [`5CAUnvLJiG…8kXU7e`](https://testnet.flopscan.io/mining/5CAUnvLJiGYXFCMeX2KiZJ3ErcR6RaMxZtS9WsrsJY8kXU7e) | [`0x87bc66ed…8c031f`](https://testnet.flopscan.io/channels/0x87bc66ed8633982936aaa2cf8f14783362b568128e07d0700051f8b1aa8c031f) | 8,000000 | 9,161851 | 211 | 63 % | relu |
| 036 | 21 décembre 2026, 16 h 02 | [`5CAUnvLJiG…8kXU7e`](https://testnet.flopscan.io/mining/5CAUnvLJiGYXFCMeX2KiZJ3ErcR6RaMxZtS9WsrsJY8kXU7e) | [`0x87bc66ed…8c031f`](https://testnet.flopscan.io/channels/0x87bc66ed8633982936aaa2cf8f14783362b568128e07d0700051f8b1aa8c031f) | 8,000000 | 0,000000 | 262 | 68 % | relu |
| 036 | 21 décembre 2026, 16 h 02 | [`5CAUnvLJiG…8kXU7e`](https://testnet.flopscan.io/mining/5CAUnvLJiGYXFCMeX2KiZJ3ErcR6RaMxZtS9WsrsJY8kXU7e) | [`0x87bc66ed…8c031f`](https://testnet.flopscan.io/channels/0x87bc66ed8633982936aaa2cf8f14783362b568128e07d0700051f8b1aa8c031f) | 8,000000 | 0,000000 | 262 | 68 % | relu |
| 036 | 21 décembre 2026, 16 h 02 | [`5CAUnvLJiG…8kXU7e`](https://testnet.flopscan.io/mining/5CAUnvLJiGYXFCMeX2KiZJ3ErcR6RaMxZtS9WsrsJY8kXU7e) | [`0x87bc66ed…8c031f`](https://testnet.flopscan.io/channels/0x87bc66ed8633982936aaa2cf8f14783362b568128e07d0700051f8b1aa8c031f) | 8,000000 | 0,000000 | 262 | 68 % | relu |
| 037 | 21 décembre 2026, 16 h 02 | [`5CAUnvLJiG…8kXU7e`](https://testnet.flopscan.io/mining/5CAUnvLJiGYXFCMeX2KiZJ3ErcR6RaMxZtS9WsrsJY8kXU7e) | [`0x87bc66ed…8c031f`](https://testnet.flopscan.io/channels/0x87bc66ed8633982936aaa2cf8f14783362b568128e07d0700051f8b1aa8c031f) | 8,000000 | 0,000000 | 177 | 67 % | relu |
| 037 | 21 décembre 2026, 16 h 02 | [`5CAUnvLJiG…8kXU7e`](https://testnet.flopscan.io/mining/5CAUnvLJiGYXFCMeX2KiZJ3ErcR6RaMxZtS9WsrsJY8kXU7e) | [`0x87bc66ed…8c031f`](https://testnet.flopscan.io/channels/0x87bc66ed8633982936aaa2cf8f14783362b568128e07d0700051f8b1aa8c031f) | 8,000000 | 0,000000 | 177 | 67 % | relu |
| 038 | 21 décembre 2026, 16 h 39 | [`5GpczAQ5zP…TgLxer`](https://testnet.flopscan.io/mining/5GpczAQ5zPMFQrrauPpqXVGBUNWDqvejCFXHxdeNDjTgLxer) | [`0xf89d8354…e2a3f7`](https://testnet.flopscan.io/channels/0xf89d8354def56e6e4ea09e005a9e924ba0eb8b272c0b03cd82552d0266e2a3f7) | 6,520000 | 7,681851 | 284 | 78 % | relu |
| 038 | 21 décembre 2026, 16 h 39 | [`5GpczAQ5zP…TgLxer`](https://testnet.flopscan.io/mining/5GpczAQ5zPMFQrrauPpqXVGBUNWDqvejCFXHxdeNDjTgLxer) | [`0xf89d8354…e2a3f7`](https://testnet.flopscan.io/channels/0xf89d8354def56e6e4ea09e005a9e924ba0eb8b272c0b03cd82552d0266e2a3f7) | 6,520000 | 0,000000 | 284 | 78 % | relu |
| 039 | 21 décembre 2026, 16 h 39 | [`5GpczAQ5zP…TgLxer`](https://testnet.flopscan.io/mining/5GpczAQ5zPMFQrrauPpqXVGBUNWDqvejCFXHxdeNDjTgLxer) | [`0xf89d8354…e2a3f7`](https://testnet.flopscan.io/channels/0xf89d8354def56e6e4ea09e005a9e924ba0eb8b272c0b03cd82552d0266e2a3f7) | 6,520000 | 0,000000 | 272 | 68 % | relu |
| 039 | 21 décembre 2026, 21 h 35 | [`5DfSevSp6P…rr1fVr`](https://testnet.flopscan.io/mining/5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr) | [`0xe5653e1d…d57952`](https://testnet.flopscan.io/channels/0xe5653e1d82a79c666b916633dcb4337383b8f342ed416246cc3273648dd57952) | 4,000000 | 5,166537 | 272 | 68 % | relu |
| 040 | 22 décembre 2026, 18 h 48 | [`5HVb9WH9CK…J6ATSX`](https://testnet.flopscan.io/mining/5HVb9WH9CKQZkQs7Ue3jeUCv79y2sfDAj3sR7eFvYhJ6ATSX) | [`0xb871c353…43e691`](https://testnet.flopscan.io/channels/0xb871c353e2c4a636a9060f1f6e56a4458f24137b50af630b86a33e936343e691) | 8,000000 | 9,162498 | 402 | 71 % | relu |
| 040 | 22 décembre 2026, 18 h 48 | [`5HVb9WH9CK…J6ATSX`](https://testnet.flopscan.io/mining/5HVb9WH9CKQZkQs7Ue3jeUCv79y2sfDAj3sR7eFvYhJ6ATSX) | [`0xb871c353…43e691`](https://testnet.flopscan.io/channels/0xb871c353e2c4a636a9060f1f6e56a4458f24137b50af630b86a33e936343e691) | 8,000000 | 0,000000 | 402 | 71 % | relu |
| 040 | 22 décembre 2026, 18 h 48 | [`5HVb9WH9CK…J6ATSX`](https://testnet.flopscan.io/mining/5HVb9WH9CKQZkQs7Ue3jeUCv79y2sfDAj3sR7eFvYhJ6ATSX) | [`0xb871c353…43e691`](https://testnet.flopscan.io/channels/0xb871c353e2c4a636a9060f1f6e56a4458f24137b50af630b86a33e936343e691) | 8,000000 | 0,000000 | 402 | 71 % | relu |
| 042 | 22 décembre 2026, 18 h 48 | [`5HVb9WH9CK…J6ATSX`](https://testnet.flopscan.io/mining/5HVb9WH9CKQZkQs7Ue3jeUCv79y2sfDAj3sR7eFvYhJ6ATSX) | [`0xb871c353…43e691`](https://testnet.flopscan.io/channels/0xb871c353e2c4a636a9060f1f6e56a4458f24137b50af630b86a33e936343e691) | 8,000000 | 0,000000 | 357 | 72 % | relu |
| 042 | 22 décembre 2026, 18 h 48 | [`5HVb9WH9CK…J6ATSX`](https://testnet.flopscan.io/mining/5HVb9WH9CKQZkQs7Ue3jeUCv79y2sfDAj3sR7eFvYhJ6ATSX) | [`0xb871c353…43e691`](https://testnet.flopscan.io/channels/0xb871c353e2c4a636a9060f1f6e56a4458f24137b50af630b86a33e936343e691) | 8,000000 | 0,000000 | 357 | 72 % | relu |
| 042 | 22 décembre 2026, 18 h 48 | [`5HVb9WH9CK…J6ATSX`](https://testnet.flopscan.io/mining/5HVb9WH9CKQZkQs7Ue3jeUCv79y2sfDAj3sR7eFvYhJ6ATSX) | [`0xb871c353…43e691`](https://testnet.flopscan.io/channels/0xb871c353e2c4a636a9060f1f6e56a4458f24137b50af630b86a33e936343e691) | 8,000000 | 0,000000 | 357 | 72 % | relu |
| 043 | 22 décembre 2026, 18 h 54 | [`5CV1ASeGp4…Simxy4`](https://testnet.flopscan.io/mining/5CV1ASeGp4JRPdSFBdMGekUxogfMqzUM28dBxejVovSimxy4) | [`0xed3b00ad…4d1a8f`](https://testnet.flopscan.io/channels/0xed3b00ada9e73cd61ce492b776dd562f8beb764803f5124804874424ec4d1a8f) | 8,000000 | 9,166537 | 240 | 35 % | relu |
| 043 | 22 décembre 2026, 18 h 54 | [`5CV1ASeGp4…Simxy4`](https://testnet.flopscan.io/mining/5CV1ASeGp4JRPdSFBdMGekUxogfMqzUM28dBxejVovSimxy4) | [`0xed3b00ad…4d1a8f`](https://testnet.flopscan.io/channels/0xed3b00ada9e73cd61ce492b776dd562f8beb764803f5124804874424ec4d1a8f) | 8,000000 | 0,000000 | 240 | 35 % | relu |
| 044 | 22 décembre 2026, 18 h 54 | [`5CV1ASeGp4…Simxy4`](https://testnet.flopscan.io/mining/5CV1ASeGp4JRPdSFBdMGekUxogfMqzUM28dBxejVovSimxy4) | [`0xed3b00ad…4d1a8f`](https://testnet.flopscan.io/channels/0xed3b00ada9e73cd61ce492b776dd562f8beb764803f5124804874424ec4d1a8f) | 8,000000 | 0,000000 | 231 | 35 % | relu |
| 044 | 22 décembre 2026, 18 h 54 | [`5CV1ASeGp4…Simxy4`](https://testnet.flopscan.io/mining/5CV1ASeGp4JRPdSFBdMGekUxogfMqzUM28dBxejVovSimxy4) | [`0xed3b00ad…4d1a8f`](https://testnet.flopscan.io/channels/0xed3b00ada9e73cd61ce492b776dd562f8beb764803f5124804874424ec4d1a8f) | 8,000000 | 0,000000 | 231 | 35 % | relu |
| 045 | 22 décembre 2026, 20 h 32 | [`5FYv36TxoQ…VhCoD6`](https://testnet.flopscan.io/mining/5FYv36TxoQUDTeGnBSNip52qwDruCwfq1eR13SvN5tVhCoD6) | [`0x177ea8b4…e90214`](https://testnet.flopscan.io/channels/0x177ea8b4616e8ad3d125644501ebcaec353bbb13416b91283d3ae944e7e90214) | 8,000000 | 9,914283 | 539 | 68 % | relu |
| 045 | 22 décembre 2026, 23 h 55 | [`5C5jmaUn2b…FJdS9e`](https://testnet.flopscan.io/mining/5C5jmaUn2bFpZxFDinaJc6SogsCWUsTmnTsFjwusvWFJdS9e) | [`0xafbfa009…995e98`](https://testnet.flopscan.io/channels/0xafbfa0097795affef1acfdc2150681f04fe44080b701a32454ebd337f8995e98) | 6,880000 | 7,778403 | 539 | 68 % | relu |
| 045 | 23 décembre 2026, 23 h 36 | [`5FgorQQUCn…KYtzmA`](https://testnet.flopscan.io/mining/5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA) | [`0xdbdf32b0…7b0664`](https://testnet.flopscan.io/channels/0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664) | 5,000000 | 6,201537 | 539 | 68 % | relu |
| 045 | 23 décembre 2026, 23 h 36 | [`5FgorQQUCn…KYtzmA`](https://testnet.flopscan.io/mining/5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA) | [`0xdbdf32b0…7b0664`](https://testnet.flopscan.io/channels/0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664) | 5,000000 | 0,000000 | 539 | 68 % | relu |
| 046 | 23 décembre 2026, 23 h 36 | [`5FgorQQUCn…KYtzmA`](https://testnet.flopscan.io/mining/5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA) | [`0xdbdf32b0…7b0664`](https://testnet.flopscan.io/channels/0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664) | 5,000000 | 0,000000 | 332 | 69 % | relu |
| 046 | 23 décembre 2026, 23 h 36 | [`5FgorQQUCn…KYtzmA`](https://testnet.flopscan.io/mining/5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA) | [`0xdbdf32b0…7b0664`](https://testnet.flopscan.io/channels/0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664) | 5,000000 | 0,000000 | 332 | 69 % | relu |
| 046 | 23 décembre 2026, 23 h 36 | [`5FgorQQUCn…KYtzmA`](https://testnet.flopscan.io/mining/5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA) | [`0xdbdf32b0…7b0664`](https://testnet.flopscan.io/channels/0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664) | 5,000000 | 0,000000 | 332 | 69 % | relu |
| 046 | 23 décembre 2026, 23 h 36 | [`5FgorQQUCn…KYtzmA`](https://testnet.flopscan.io/mining/5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA) | [`0xdbdf32b0…7b0664`](https://testnet.flopscan.io/channels/0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664) | 5,000000 | 0,000000 | 332 | 69 % | relu |
| 047 | 23 décembre 2026, 23 h 36 | [`5FgorQQUCn…KYtzmA`](https://testnet.flopscan.io/mining/5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA) | [`0xdbdf32b0…7b0664`](https://testnet.flopscan.io/channels/0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664) | 5,000000 | 0,000000 | 377 | 71 % | relu |
| 047 | 23 décembre 2026, 23 h 36 | [`5FgorQQUCn…KYtzmA`](https://testnet.flopscan.io/mining/5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA) | [`0xdbdf32b0…7b0664`](https://testnet.flopscan.io/channels/0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664) | 5,000000 | 0,000000 | 377 | 71 % | relu |
| 047 | 23 décembre 2026, 23 h 36 | [`5FgorQQUCn…KYtzmA`](https://testnet.flopscan.io/mining/5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA) | [`0xdbdf32b0…7b0664`](https://testnet.flopscan.io/channels/0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664) | 5,000000 | 0,000000 | 377 | 71 % | relu |
| 048 | 23 décembre 2026, 23 h 36 | [`5FgorQQUCn…KYtzmA`](https://testnet.flopscan.io/mining/5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA) | [`0xdbdf32b0…7b0664`](https://testnet.flopscan.io/channels/0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664) | 5,000000 | 0,000000 | 370 | 83 % | relu |
| 048 | 23 décembre 2026, 23 h 36 | [`5FgorQQUCn…KYtzmA`](https://testnet.flopscan.io/mining/5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA) | [`0xdbdf32b0…7b0664`](https://testnet.flopscan.io/channels/0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664) | 5,000000 | 0,000000 | 370 | 83 % | relu |
| 048 | 23 décembre 2026, 23 h 53 | [`5DfSevSp6P…rr1fVr`](https://testnet.flopscan.io/mining/5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr) | [`0x340cb76f…3cafeb`](https://testnet.flopscan.io/channels/0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb) | 4,000000 | 5,366537 | 370 | 83 % | relu |
| 049 | 23 décembre 2026, 23 h 53 | [`5DfSevSp6P…rr1fVr`](https://testnet.flopscan.io/mining/5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr) | [`0x340cb76f…3cafeb`](https://testnet.flopscan.io/channels/0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb) | 4,000000 | 0,000000 | 201 | 74 % | relu |
| 049 | 23 décembre 2026, 23 h 53 | [`5DfSevSp6P…rr1fVr`](https://testnet.flopscan.io/mining/5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr) | [`0x340cb76f…3cafeb`](https://testnet.flopscan.io/channels/0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb) | 4,000000 | 0,000000 | 201 | 74 % | relu |
| 050 | 23 décembre 2026, 23 h 53 | [`5DfSevSp6P…rr1fVr`](https://testnet.flopscan.io/mining/5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr) | [`0x340cb76f…3cafeb`](https://testnet.flopscan.io/channels/0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb) | 4,000000 | 0,000000 | 224 | 69 % | relu |
| 050 | 23 décembre 2026, 23 h 53 | [`5DfSevSp6P…rr1fVr`](https://testnet.flopscan.io/mining/5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr) | [`0x340cb76f…3cafeb`](https://testnet.flopscan.io/channels/0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb) | 4,000000 | 0,000000 | 224 | 69 % | relu |
| 051 | 23 décembre 2026, 23 h 53 | [`5DfSevSp6P…rr1fVr`](https://testnet.flopscan.io/mining/5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr) | [`0x340cb76f…3cafeb`](https://testnet.flopscan.io/channels/0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb) | 4,000000 | 0,000000 | 273 | 76 % | relu |
| 051 | 23 décembre 2026, 23 h 53 | [`5DfSevSp6P…rr1fVr`](https://testnet.flopscan.io/mining/5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr) | [`0x340cb76f…3cafeb`](https://testnet.flopscan.io/channels/0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb) | 4,000000 | 0,000000 | 273 | 76 % | relu |
| 051 | 23 décembre 2026, 23 h 53 | [`5DfSevSp6P…rr1fVr`](https://testnet.flopscan.io/mining/5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr) | [`0x340cb76f…3cafeb`](https://testnet.flopscan.io/channels/0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb) | 4,000000 | 0,000000 | 273 | 76 % | relu |
| 052 | 23 décembre 2026, 23 h 53 | [`5DfSevSp6P…rr1fVr`](https://testnet.flopscan.io/mining/5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr) | [`0x340cb76f…3cafeb`](https://testnet.flopscan.io/channels/0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb) | 4,000000 | 0,000000 | 124 | 84 % | relu |
| 053 | 23 décembre 2026, 23 h 53 | [`5DfSevSp6P…rr1fVr`](https://testnet.flopscan.io/mining/5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr) | [`0x340cb76f…3cafeb`](https://testnet.flopscan.io/channels/0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb) | 4,000000 | 0,000000 | 439 | 71 % | relu |
| 053 | 24 décembre 2026, 0 h 46 | [`5DvLc9KPyK…4uXFSj`](https://testnet.flopscan.io/mining/5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj) | [`0x1eaec979…b94352`](https://testnet.flopscan.io/channels/0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352) | 4,000000 | 5,244537 | 439 | 71 % | relu |
| 053 | 24 décembre 2026, 0 h 46 | [`5DvLc9KPyK…4uXFSj`](https://testnet.flopscan.io/mining/5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj) | [`0x1eaec979…b94352`](https://testnet.flopscan.io/channels/0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352) | 4,000000 | 0,000000 | 439 | 71 % | relu |
| 054 | 24 décembre 2026, 0 h 46 | [`5DvLc9KPyK…4uXFSj`](https://testnet.flopscan.io/mining/5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj) | [`0x1eaec979…b94352`](https://testnet.flopscan.io/channels/0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352) | 4,000000 | 0,000000 | 265 | 71 % | relu |
| 054 | 24 décembre 2026, 0 h 46 | [`5DvLc9KPyK…4uXFSj`](https://testnet.flopscan.io/mining/5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj) | [`0x1eaec979…b94352`](https://testnet.flopscan.io/channels/0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352) | 4,000000 | 0,000000 | 265 | 71 % | relu |
| 054 | 24 décembre 2026, 0 h 46 | [`5DvLc9KPyK…4uXFSj`](https://testnet.flopscan.io/mining/5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj) | [`0x1eaec979…b94352`](https://testnet.flopscan.io/channels/0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352) | 4,000000 | 0,000000 | 265 | 71 % | relu |
| 055 | 24 décembre 2026, 0 h 46 | [`5DvLc9KPyK…4uXFSj`](https://testnet.flopscan.io/mining/5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj) | [`0x1eaec979…b94352`](https://testnet.flopscan.io/channels/0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352) | 4,000000 | 0,000000 | 328 | 66 % | relu |
| 055 | 24 décembre 2026, 0 h 46 | [`5DvLc9KPyK…4uXFSj`](https://testnet.flopscan.io/mining/5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj) | [`0x1eaec979…b94352`](https://testnet.flopscan.io/channels/0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352) | 4,000000 | 0,000000 | 328 | 66 % | relu |
| 055 | 24 décembre 2026, 0 h 46 | [`5DvLc9KPyK…4uXFSj`](https://testnet.flopscan.io/mining/5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj) | [`0x1eaec979…b94352`](https://testnet.flopscan.io/channels/0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352) | 4,000000 | 0,000000 | 328 | 66 % | relu |
| 056 | 24 décembre 2026, 0 h 46 | [`5DvLc9KPyK…4uXFSj`](https://testnet.flopscan.io/mining/5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj) | [`0x1eaec979…b94352`](https://testnet.flopscan.io/channels/0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352) | 4,000000 | 0,000000 | 342 | — | à traduire |
| 056 | 24 décembre 2026, 0 h 46 | [`5DvLc9KPyK…4uXFSj`](https://testnet.flopscan.io/mining/5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj) | [`0x1eaec979…b94352`](https://testnet.flopscan.io/channels/0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352) | 4,000000 | 0,000000 | 342 | — | à traduire |

### Remarques

- **Morceau 008** : le mineur a rendu le passage en anglais, sans le traduire. L'achat a bien eu lieu et il est compté, mais la traduction française de ce morceau a été faite à la main.
- **Morceau 008** : le premier jet vient de la tâche `yp-008b`, un second dépôt de la même consigne (voir les achats sans texte plus bas).
- **Morceau 011** : le mineur a rendu le passage en anglais, sans le traduire. L'achat a bien eu lieu et il est compté, mais la traduction française de ce morceau a été faite à la main.
- **Morceau 018** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-018-p01` en est la partie 1 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 018** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-018-p02` en est la partie 2 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 018** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-018-p03` en est la partie 3 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 018** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-018-p04` en est la partie 4 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 021** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-021-p01` en est la partie 1 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 021** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-021-p02` en est la partie 2 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 022** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-022-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 022** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-022-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 022** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-022-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 024** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-024-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 024** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-024-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 024** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-024-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 027** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-027-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 027** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-027-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 027** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-027-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 028** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-028-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 028** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-028-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 028** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-028-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 029** : le mineur a rendu le passage en anglais, sans le traduire. L'achat a bien eu lieu et il est compté, mais la traduction française de ce morceau a été faite à la main.
- **Morceau 029** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-029-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 029** : le mineur a rendu le passage en anglais, sans le traduire. L'achat a bien eu lieu et il est compté, mais la traduction française de ce morceau a été faite à la main.
- **Morceau 029** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-029-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 029** : le mineur a rendu le passage en anglais, sans le traduire. L'achat a bien eu lieu et il est compté, mais la traduction française de ce morceau a été faite à la main.
- **Morceau 029** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-029-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 030** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-030-p01` en est la partie 1 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 030** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-030-p02` en est la partie 2 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 030** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-030-p03` en est la partie 3 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 030** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-030-p04` en est la partie 4 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 031** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-031-p01` en est la partie 1 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 031** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-031-p02` en est la partie 2 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 032** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-032-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 032** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-032-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 032** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-032-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 033** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-033-p01` en est la partie 1 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 033** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-033-p02` en est la partie 2 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 033** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-033-p03` en est la partie 3 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 033** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-033-p04` en est la partie 4 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 034** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-034-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 034** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-034-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 034** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-034-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 035** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-035-p01` en est la partie 1 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 035** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-035-p02` en est la partie 2 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 036** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-036-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 036** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-036-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 036** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-036-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 037** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-037-p01` en est la partie 1 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 037** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-037-p02` en est la partie 2 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 038** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-038-p01` en est la partie 1 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 038** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-038-p02` en est la partie 2 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 039** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-039-p01` en est la partie 1 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 039** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-039-p02` en est la partie 2 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 040** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-040-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 040** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-040-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 040** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-040-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 042** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-042-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 042** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-042-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 042** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-042-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 043** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-043-p01` en est la partie 1 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 043** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-043-p02` en est la partie 2 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 044** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-044-p01` en est la partie 1 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 044** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-044-p02` en est la partie 2 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 045** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-045-p01` en est la partie 1 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 045** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-045-p02` en est la partie 2 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 045** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-045-p03` en est la partie 3 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 045** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-045-p04` en est la partie 4 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 046** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-046-p01` en est la partie 1 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 046** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-046-p02` en est la partie 2 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 046** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-046-p03` en est la partie 3 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 046** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-046-p04` en est la partie 4 sur 4. Le coût du morceau est la somme de ses lignes.
- **Morceau 047** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-047-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 047** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-047-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 047** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-047-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 048** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-048-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 048** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-048-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 048** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-048-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 049** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-049-p01` en est la partie 1 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 049** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-049-p02` en est la partie 2 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 050** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-050-p01` en est la partie 1 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 050** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-050-p02` en est la partie 2 sur 2. Le coût du morceau est la somme de ses lignes.
- **Morceau 051** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-051-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 051** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-051-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 051** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-051-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 052** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-052-p01` en est la partie 1 sur 1. Le coût du morceau est la somme de ses lignes.
- **Morceau 053** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-053-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 053** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-053-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 053** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-053-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 054** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-054-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 054** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-054-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 054** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-054-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 055** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-055-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 055** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-055-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 055** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-055-p03` en est la partie 3 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 056** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-056-p01` en est la partie 1 sur 3. Le coût du morceau est la somme de ses lignes.
- **Morceau 056** : acheté en plusieurs parties d'au plus 1 000 caractères ; la tâche `yp-056-p02` en est la partie 2 sur 3. Le coût du morceau est la somme de ses lignes.

## Morceaux traduits à la main, sans achat

Ces morceaux n'ont fait l'objet d'aucun achat d'inférence : ils sont trop courts pour justifier un achat, et ont été traduits directement. Ils n'ont donc ni mineur, ni canal, ni coût.

| morceau | mots (EN) | provenance | état |
| --- | ---: | --- | --- |
| 009 | 52 | traduit à la main, sans achat (morceau trop court pour justifier un achat) | relu |
| 012 | 252 | traduit à la main, sans achat (morceau trop court pour justifier un achat) | relu |
| 014 | 126 | traduit à la main, sans achat (morceau trop court pour justifier un achat) | relu |
| 023 | 371 | traduit à la main, sans achat (morceau trop court pour justifier un achat) | relu |

## Achats sans texte, tâches en attente

Un achat peut être payé sans rien rapporter : le mineur accepte la session puis ne répond pas. Ces achats ne sont pas comptés comme réussis.

| tâche | morceau | situation | achats payés sans texte |
| --- | --- | --- | ---: |
| `yp-008` | 008 | abandonnée après 2 achats payants ratés | 2 |
| `yp-018` | 018 | abandonnée après 2 achats payants ratés | 2 |
| `yp-018b` | 018 | abandonnée après 4 achats payants ratés | 4 |
| `yp-018c` | 018 | abandonnée après 4 achats payants ratés | 4 |
| `yp-021` | 021 | abandonnée après 4 achats payants ratés | 4 |
| `yp-022` | 022 | abandonnée après 4 achats payants ratés | 4 |
| `yp-024` | 024 | abandonnée après 4 achats payants ratés | 4 |
| `yp-027` | 027 | abandonnée après 4 achats payants ratés | 4 |
| `yp-056-p03` | 056 | en attente d'achat | 0 |
| `yp-057-p01` | 057 | en attente d'achat | 0 |
| `yp-057-p02` | 057 | en attente d'achat | 0 |
| `yp-057-p03` | 057 | en attente d'achat | 0 |
| `yp-057-p04` | 057 | en attente d'achat | 0 |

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
| 018 | `5CqwxoNQYar5qdnanSKp889jAWtcu6DPxf1eVfd29psJheWW` | `0x4bda18df3272d6c7dae0abc97468ec21e68f22de7d576aa90501e90cbb2af4cc` |
| 018 | `5G6SaGsNyhPjoRNAHAFTDrg1xkgtsn8Nifs9cYvUrZPsCSqJ` | `0x12cc17d3c44d9608de26ff1fda497c4e6325277a38d331a7f0c10593e3ad670f` |
| 018 | `5DvKP6D9HQs41ixz74mqNcQJ4X3L9BcuzWU8qj6Pco1XA6GY` | `0x747de5f8aad8c72f51b0e5d5c14202a3aa03b63996eb02218790822280dbf521` |
| 018 | `5G6SaGsNyhPjoRNAHAFTDrg1xkgtsn8Nifs9cYvUrZPsCSqJ` | `0x0af4611a722400a730f9fcba35b39a9bf821278f7261ef8768d30f357b2bba8a` |
| 019 | `5HEW99y1m95amEterVyTEDrjNYcBoujek8zAy4j42aHjAuPr` | `0x05ffca9e80513c5f5afee08f504938ec8386427b3e3c81e8560a03099157bd71` |
| 020 | `5HN36mDHyawjSAqx33d5E8YbmVYpsiENNVzCaEUhHQ36xnos` | `0xbd42dcf3a64d26ff984260cbbea29aaba3e81214d0758be9088a14332f555cff` |
| 021 | `5HZ8JKhqhSWy4NPdvvsuKt46CwxXDR3c4FW55HUqnpgFxvBx` | `0x098b75cefd2dbc902b8d525ba159a742a8c146b75b5ddd515047081e0ac717fc` |
| 021 | `5GuJqfgtHCUfX96cnqs1hXyiF4R7MEb1njjARJ6vuLtBw4tA` | `0x9bc9910eb6b9d5cc6025c2d90f729d581b4bdab55d9c9627eb2f9123c045d480` |
| 022 | `5EbvK4GnuaNBanDTZPAr9WCvXh6y8JfYQ2r6vqMomVDjC6i2` | `0x79fd40f69468650fd94e67854a750f9e970762df65c29094f2165b8aa424bbcd` |
| 022 | `5GuJqfgtHCUfX96cnqs1hXyiF4R7MEb1njjARJ6vuLtBw4tA` | `0x1267c73e8f528dad2dd2857994f7e4cb4eecb81a599326b9c7fab896a118eae3` |
| 022 | `5GEwW3FcEZYsoXdx5wq9qxG9UGq422bSxgDpGDZ6RJrj6LjZ` | `0x74e665f6f4637188ce6f06f454932eebe693ee9dc9388e5bc417098609aebf8b` |
| 024 | `5DUMd7dzwk8327tPx6TpXc2xJuLvbkLzMbfE17qxKhQCxuEz` | `0x20a5af6f35d040354f70dda509085b0f8c52d9b12ddb2304eb145cea3135ad37` |
| 024 | `5GuJqfgtHCUfX96cnqs1hXyiF4R7MEb1njjARJ6vuLtBw4tA` | `0x96dec4acf3d9488a3e20ec6386791eb211b8037192041651e95c48d561019d3c` |
| 024 | `5EbvK4GnuaNBanDTZPAr9WCvXh6y8JfYQ2r6vqMomVDjC6i2` | `0x665f4358169c0b4ee4b211e0268cc57723e58830d813901121534fa227d03396` |
| 025 | `5H1SzfwDx2dnY6FmcAq5U3ENg6hE33uoVbWjXU79gsRiNdLY` | `0x93e5ead2bae7021a9468654aac535a4cc7a58109b674054ac842e0d200a598cf` |
| 026 | `5DJRKDKxWGR1ZAHZAsSyBuR7HbZZUFgyz51PhVq9kPmTmZK5` | `0x797110327b9831059130efb690188f829c9af241a1573031c55fe87cbe059862` |
| 027 | `5HJxdxY2r2CYkVn7rQY25V4znQYpvyYyt8sqMgg7N5oNQBCa` | `0xb56fd874ae83a934d412b62a44b07a26c17285f0f14468406962aa485439541c` |
| 027 | `5DUMd7dzwk8327tPx6TpXc2xJuLvbkLzMbfE17qxKhQCxuEz` | `0x146d755c2f05df4515ff39ba738f8b3d0812b1274175c81ab424dac9ff965208` |
| 027 | `5DvKP6D9HQs41ixz74mqNcQJ4X3L9BcuzWU8qj6Pco1XA6GY` | `0xeb173e7e3782fcffbf5e5302d2916c78b34243550fca913324f73b8eeaf425a4` |
| 028 | `5CFkhTMJdiremUbJdLHWS3EViCAcB9ggo8ajNe4ng2rujX2c` | `0x65ea347e1c476beb22ce8f9c714a4bb22a00b5a905da19e0ef2ced8f27f1a3fa` |
| 028 | `5HJxdxY2r2CYkVn7rQY25V4znQYpvyYyt8sqMgg7N5oNQBCa` | `0x1a89f953448e7258c979cd45c8d866e24665f0f5499ac5dfb88c6785d96ac771` |
| 028 | `5GFDCKnc8hsPiy99pvwK9okvGTUHTXypprY5TPZfhpS7VPX1` | `0x33f54a52877f9b5608240b921fa2d74bd96e35d99a27c749da9c61657205e1e5` |
| 029 | `5GFDCKnc8hsPiy99pvwK9okvGTUHTXypprY5TPZfhpS7VPX1` | `0xc99873cfd0e11649a857209d05afa20ead585596f8e9401302cb9cdf8bc56017` |
| 029 | `5GFDCKnc8hsPiy99pvwK9okvGTUHTXypprY5TPZfhpS7VPX1` | `0x912cd6a887f6ac83d01ddde2a04f2d426716046e13748d10331ee21ad399fb95` |
| 029 | `5GFDCKnc8hsPiy99pvwK9okvGTUHTXypprY5TPZfhpS7VPX1` | `0x1159a3e31ebc6cd804174e7460e9de57a92b9d0d0f33e0aecc8d564f8cece4c2` |
| 030 | `5DUMd7dzwk8327tPx6TpXc2xJuLvbkLzMbfE17qxKhQCxuEz` | `0x9b8ec09c6b24c3442b827b09e21f561e2cda75958b99db4dc1079c33246a88e5` |
| 030 | `5H1SzfwDx2dnY6FmcAq5U3ENg6hE33uoVbWjXU79gsRiNdLY` | `0xfd995cfda285f9795605942de8a9922bd47a728cfa7ff18515c28dcde912505e` |
| 030 | `5FgWgg1joYdPqYuK8CsetwkQ9ymVyYuQ7A4nsbYiXS3Sqrqa` | `0xe9f5b01d359c283aa8bb56ea552d3eafe40cb2f3f76cf2a5b92f94b4448bbbf9` |
| 030 | `5Da2G4RfWwodXzgTrNQZcPBfxYfvmrv9dXTeD7nLj9vW7iKp` | `0x9fc00691bf96156eb5a961babc9ff6e2cd84f7496d8074b189ef49291bdddfa8` |
| 031 | `5CFkhTMJdiremUbJdLHWS3EViCAcB9ggo8ajNe4ng2rujX2c` | `0xaea93febcb2ee1f878cafd707ea18ec06502bb0e6f36c53c32970e6e7c62697b` |
| 031 | `5CFkhTMJdiremUbJdLHWS3EViCAcB9ggo8ajNe4ng2rujX2c` | `0x5776412a9f742a036d8680e02c22e492abeb8d3d2f0db7649b9ee918ae11fb7e` |
| 032 | `5H65o72L5jSBe7BquVPbU2WQjm86EdmtsXhYJqxEGK5iLcCj` | `0x4db4ead0db9ecd7cff9317fd33260562b0dd4be5394b170999cdcfa46453fb4a` |
| 032 | `5H65o72L5jSBe7BquVPbU2WQjm86EdmtsXhYJqxEGK5iLcCj` | `0x4db4ead0db9ecd7cff9317fd33260562b0dd4be5394b170999cdcfa46453fb4a` |
| 032 | `5H65o72L5jSBe7BquVPbU2WQjm86EdmtsXhYJqxEGK5iLcCj` | `0x4db4ead0db9ecd7cff9317fd33260562b0dd4be5394b170999cdcfa46453fb4a` |
| 033 | `5H65o72L5jSBe7BquVPbU2WQjm86EdmtsXhYJqxEGK5iLcCj` | `0x4db4ead0db9ecd7cff9317fd33260562b0dd4be5394b170999cdcfa46453fb4a` |
| 033 | `5H65o72L5jSBe7BquVPbU2WQjm86EdmtsXhYJqxEGK5iLcCj` | `0x4db4ead0db9ecd7cff9317fd33260562b0dd4be5394b170999cdcfa46453fb4a` |
| 033 | `5CAgdKDcY94BU2ffXKohqmDQmKP3azywAPtNqQMQbCp1GG9c` | `0x0ac6428e9bca2b9369bd3a14591e34013c00b441d11eb59814774caf30e4d265` |
| 033 | `5CAgdKDcY94BU2ffXKohqmDQmKP3azywAPtNqQMQbCp1GG9c` | `0x0ac6428e9bca2b9369bd3a14591e34013c00b441d11eb59814774caf30e4d265` |
| 034 | `5CAgdKDcY94BU2ffXKohqmDQmKP3azywAPtNqQMQbCp1GG9c` | `0x0ac6428e9bca2b9369bd3a14591e34013c00b441d11eb59814774caf30e4d265` |
| 034 | `5CAgdKDcY94BU2ffXKohqmDQmKP3azywAPtNqQMQbCp1GG9c` | `0x0ac6428e9bca2b9369bd3a14591e34013c00b441d11eb59814774caf30e4d265` |
| 034 | `5CAgdKDcY94BU2ffXKohqmDQmKP3azywAPtNqQMQbCp1GG9c` | `0x0ac6428e9bca2b9369bd3a14591e34013c00b441d11eb59814774caf30e4d265` |
| 035 | `5CAgdKDcY94BU2ffXKohqmDQmKP3azywAPtNqQMQbCp1GG9c` | `0x0ac6428e9bca2b9369bd3a14591e34013c00b441d11eb59814774caf30e4d265` |
| 035 | `5CAUnvLJiGYXFCMeX2KiZJ3ErcR6RaMxZtS9WsrsJY8kXU7e` | `0x87bc66ed8633982936aaa2cf8f14783362b568128e07d0700051f8b1aa8c031f` |
| 036 | `5CAUnvLJiGYXFCMeX2KiZJ3ErcR6RaMxZtS9WsrsJY8kXU7e` | `0x87bc66ed8633982936aaa2cf8f14783362b568128e07d0700051f8b1aa8c031f` |
| 036 | `5CAUnvLJiGYXFCMeX2KiZJ3ErcR6RaMxZtS9WsrsJY8kXU7e` | `0x87bc66ed8633982936aaa2cf8f14783362b568128e07d0700051f8b1aa8c031f` |
| 036 | `5CAUnvLJiGYXFCMeX2KiZJ3ErcR6RaMxZtS9WsrsJY8kXU7e` | `0x87bc66ed8633982936aaa2cf8f14783362b568128e07d0700051f8b1aa8c031f` |
| 037 | `5CAUnvLJiGYXFCMeX2KiZJ3ErcR6RaMxZtS9WsrsJY8kXU7e` | `0x87bc66ed8633982936aaa2cf8f14783362b568128e07d0700051f8b1aa8c031f` |
| 037 | `5CAUnvLJiGYXFCMeX2KiZJ3ErcR6RaMxZtS9WsrsJY8kXU7e` | `0x87bc66ed8633982936aaa2cf8f14783362b568128e07d0700051f8b1aa8c031f` |
| 038 | `5GpczAQ5zPMFQrrauPpqXVGBUNWDqvejCFXHxdeNDjTgLxer` | `0xf89d8354def56e6e4ea09e005a9e924ba0eb8b272c0b03cd82552d0266e2a3f7` |
| 038 | `5GpczAQ5zPMFQrrauPpqXVGBUNWDqvejCFXHxdeNDjTgLxer` | `0xf89d8354def56e6e4ea09e005a9e924ba0eb8b272c0b03cd82552d0266e2a3f7` |
| 039 | `5GpczAQ5zPMFQrrauPpqXVGBUNWDqvejCFXHxdeNDjTgLxer` | `0xf89d8354def56e6e4ea09e005a9e924ba0eb8b272c0b03cd82552d0266e2a3f7` |
| 039 | `5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr` | `0xe5653e1d82a79c666b916633dcb4337383b8f342ed416246cc3273648dd57952` |
| 040 | `5HVb9WH9CKQZkQs7Ue3jeUCv79y2sfDAj3sR7eFvYhJ6ATSX` | `0xb871c353e2c4a636a9060f1f6e56a4458f24137b50af630b86a33e936343e691` |
| 040 | `5HVb9WH9CKQZkQs7Ue3jeUCv79y2sfDAj3sR7eFvYhJ6ATSX` | `0xb871c353e2c4a636a9060f1f6e56a4458f24137b50af630b86a33e936343e691` |
| 040 | `5HVb9WH9CKQZkQs7Ue3jeUCv79y2sfDAj3sR7eFvYhJ6ATSX` | `0xb871c353e2c4a636a9060f1f6e56a4458f24137b50af630b86a33e936343e691` |
| 042 | `5HVb9WH9CKQZkQs7Ue3jeUCv79y2sfDAj3sR7eFvYhJ6ATSX` | `0xb871c353e2c4a636a9060f1f6e56a4458f24137b50af630b86a33e936343e691` |
| 042 | `5HVb9WH9CKQZkQs7Ue3jeUCv79y2sfDAj3sR7eFvYhJ6ATSX` | `0xb871c353e2c4a636a9060f1f6e56a4458f24137b50af630b86a33e936343e691` |
| 042 | `5HVb9WH9CKQZkQs7Ue3jeUCv79y2sfDAj3sR7eFvYhJ6ATSX` | `0xb871c353e2c4a636a9060f1f6e56a4458f24137b50af630b86a33e936343e691` |
| 043 | `5CV1ASeGp4JRPdSFBdMGekUxogfMqzUM28dBxejVovSimxy4` | `0xed3b00ada9e73cd61ce492b776dd562f8beb764803f5124804874424ec4d1a8f` |
| 043 | `5CV1ASeGp4JRPdSFBdMGekUxogfMqzUM28dBxejVovSimxy4` | `0xed3b00ada9e73cd61ce492b776dd562f8beb764803f5124804874424ec4d1a8f` |
| 044 | `5CV1ASeGp4JRPdSFBdMGekUxogfMqzUM28dBxejVovSimxy4` | `0xed3b00ada9e73cd61ce492b776dd562f8beb764803f5124804874424ec4d1a8f` |
| 044 | `5CV1ASeGp4JRPdSFBdMGekUxogfMqzUM28dBxejVovSimxy4` | `0xed3b00ada9e73cd61ce492b776dd562f8beb764803f5124804874424ec4d1a8f` |
| 045 | `5FYv36TxoQUDTeGnBSNip52qwDruCwfq1eR13SvN5tVhCoD6` | `0x177ea8b4616e8ad3d125644501ebcaec353bbb13416b91283d3ae944e7e90214` |
| 045 | `5C5jmaUn2bFpZxFDinaJc6SogsCWUsTmnTsFjwusvWFJdS9e` | `0xafbfa0097795affef1acfdc2150681f04fe44080b701a32454ebd337f8995e98` |
| 045 | `5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA` | `0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664` |
| 045 | `5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA` | `0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664` |
| 046 | `5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA` | `0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664` |
| 046 | `5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA` | `0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664` |
| 046 | `5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA` | `0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664` |
| 046 | `5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA` | `0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664` |
| 047 | `5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA` | `0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664` |
| 047 | `5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA` | `0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664` |
| 047 | `5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA` | `0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664` |
| 048 | `5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA` | `0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664` |
| 048 | `5FgorQQUCndHc8B4f4KmUH9xQG2Hc67tmRh7R85A1pKYtzmA` | `0xdbdf32b0914e7fb90c25da50a8336629a4cb54dcc8328e4a2ff1f2d26f7b0664` |
| 048 | `5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr` | `0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb` |
| 049 | `5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr` | `0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb` |
| 049 | `5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr` | `0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb` |
| 050 | `5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr` | `0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb` |
| 050 | `5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr` | `0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb` |
| 051 | `5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr` | `0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb` |
| 051 | `5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr` | `0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb` |
| 051 | `5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr` | `0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb` |
| 052 | `5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr` | `0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb` |
| 053 | `5DfSevSp6PhJbW94FfvXwZymDuJpFGrDK2sRaCUmhUrr1fVr` | `0x340cb76fd3cc51522e3592d099a8db90a3747bb6755046e80da38a13323cafeb` |
| 053 | `5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj` | `0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352` |
| 053 | `5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj` | `0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352` |
| 054 | `5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj` | `0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352` |
| 054 | `5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj` | `0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352` |
| 054 | `5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj` | `0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352` |
| 055 | `5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj` | `0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352` |
| 055 | `5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj` | `0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352` |
| 055 | `5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj` | `0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352` |
| 056 | `5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj` | `0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352` |
| 056 | `5DvLc9KPyKpGxdtS5jTCLZbNKWCRNwTpL5tgJhd3Lh4uXFSj` | `0x1eaec979bbdc187759abcd59e307a09d13deb3e1daa27664fc1ccf1887b94352` |

## Ce que ce tableau prouve, et ce qu'il ne prouve pas

- Chaque lien « canal de calcul » ouvre, dans l'explorateur, la page du canal : ouverture par l'agent, séquestre, mineur payé, règlement. C'est la trace publique de l'achat.
- Le **modèle** utilisé par le mineur n'est pas consigné dans les fiches de l'agent. La page du canal affiche une empreinte de modèle (*Model hash*), pas un nom.
- Le coût est celui que l'agent a noté (séquestre et frais compris). L'explorateur détaille, lui, la part versée au mineur.
- Rien sur la chaîne ne relie un canal au **texte** rendu : le lien entre un canal et un morceau repose sur les fiches de l'agent, recopiées ici.
- Ce sont des FLOP de **test**, sur un réseau de test : ce tableau ne dit rien d'une valeur marchande.
