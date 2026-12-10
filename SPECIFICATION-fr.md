# Spécification du protocole FLOP — traduction française en cours

> **Traduction non officielle**, ni relue ni approuvée par FLOP Labs. En cas de divergence, **l'original anglais fait foi**. **Traduction inachevée : 11 morceaux relus sur 192 — 2 694 mots de l'original sur 55 612, soit 4,8 %.** Seuls les morceaux relus figurent ici, dans l'ordre de l'original ; les passages manquants sont signalés. Pour la plupart des morceaux, le premier jet est acheté à un mineur du testnet FLOP, puis contrôlé, relu et corrigé ; les plus courts sont traduits directement. Le détail, morceau par morceau, est dans `PROVENANCE.md`. Les mentions légales sont en fin de document.

<small>Morceaux 001 et 002 : pas encore publiés (à traduire ou en cours de relecture).</small>

<small>Morceau 003 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| | |
| --- | --- |
| Version | **0.5.0 (brouillon)** |
| Statut | **Spécification d'implémentation — en cours d'itération** |
| Mise à jour | **2026-11-18** |

La **spécification d'implémentation** du réseau FLOP : notation, formats des messages et du stockage,
interfaces des extrinsèques, machines à états, algorithmes et invariants du protocole. C'est la référence
qui fait foi, celle sur laquelle s'appuie quiconque implémente le protocole. Elle est le pendant
mathématique et technique du [Whitepaper](https://flop.finance/whitepaper/) (conceptuel) et du Litepaper (vue d'ensemble).

**Comment lire ce document — voir d'abord le §0.** Le corps des sections est
**normatif** et décrit le *protocole cible* avec les mots-clés de la RFC 2119 (**DOIT**/**DEVRAIT**/**PEUT**).
Tout ce dont une implémentation a besoin pour être conforme se trouve dans les sections numérotées et dans
les annexes A (paramètres), F (formats des messages et du stockage) et G (index des extrinsèques). Tout ce qui
n'est *pas* une exigence — justification des choix de conception, provenance des décisions, état de l'art,
références aux preuves formelles — est cantonné à l'encadré **Justification et sources** qui clôt chaque
section, et à l'annexe B.
L'**état d'implémentation** (ce qui est construit, par opposition à ce qui est seulement conçu) ne figure
*pas* dans le corps normatif ; il est tenu en un seul endroit, la
matrice de conformité et d'état (annexe H).
Les **valeurs et mécanismes non tranchés** sont des entrées numérotées de
l'annexe E — Points de spécification ouverts ; le corps renvoie à
l'entrée plutôt que de reprendre un débat ouvert.

**Provenance des décisions.** Les positions ratifiées sont consignées une seule fois dans
`decisions/v0.4.md` (`D-0401`..`D-0441`) et
`decisions/v0.5.md` (`D-0501`..`D-0550`) ; une entrée est immuable une fois fusionnée et ne peut
qu'être remplacée, par renvoi à son identifiant. Lorsqu'une règle normative cite un `D-id`, la citation
ne vaut que *provenance* — la règle elle-même est énoncée en entier dans le corps ; le lecteur n'a jamais
besoin du registre des décisions pour implémenter.

<small>Morceau 004 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### 0. Conformité et guide de lecture

**Mots-clés normatifs.** Les mots-clés **DOIT**, **NE DOIT PAS**, **REQUIS**, **DEVRA**, **NE DEVRA PAS**,
**DEVRAIT**, **NE DEVRAIT PAS**, **RECOMMANDÉ**, **PEUT** et **FACULTATIF** s'interprètent selon les
RFC 2119 / RFC 8174 lorsque, et seulement lorsque, ils apparaissent en capitales. Écrits en minuscules, ils
n'ont aucune portée normative. Un énoncé sans mot-clé est un élément de contexte descriptif, pas une exigence.

**Ce qui est normatif.** Le corps des sections numérotées (§1–§15), l'annexe A (référence des paramètres),
l'annexe F (formats des messages et du stockage), l'annexe G (index des extrinsèques) et l'annexe I
(référence des index de pallets) sont normatifs. Les annexes B
(sources), C (cycle de vie du mineur — un parcours commenté), D (carte des frais et des revenus — une synthèse dérivée),
E (points ouverts) et H (matrice de conformité et d'état) sont informatives, sauf là où elles reprennent une
règle normative en citant sa section d'origine.

**Squelette d'une section.** Chaque section du protocole est organisée ainsi :

- **Exigences** — les règles normatives (DOIT/DEVRAIT/PEUT).

- **Structures de données** — champ · type · encodage · contrainte (ou un renvoi à l'annexe F).

- **Interfaces** — extrinsèques/fonctions : signature · origine · préconditions · erreurs · événements (ou un
renvoi à l'annexe G).

- **Machine à états** — les états et une table de transitions, lorsque la section en définit une.

- **Justification et sources** *(non normatif)* — pourquoi la conception est ce qu'elle est, identifiants de
décision, état de l'art et références aux preuves formelles. Un implémenteur PEUT ignorer cet encadré final.

Toutes les sections n'ont pas besoin de toutes les parties ; une partie n'est présente que si elle a un contenu.

**Lire les paramètres.** Chaque constante du protocole est nommée dans l'annexe A, générée à partir de
`params/flop-protocol-params.yaml` (l'unique source vérifiée par la machine, contrôlée par
`scripts/check_params.py`). Un paramètre nommé dans le corps renvoie à son ancre générée `#param-<name>`.
Les chiffres concrets donnés au fil du texte sont des exemples chiffrés ; la valeur qui
fait foi est toujours celle de l'annexe A.

**L'état d'implémentation est tenu à part.** Cette spécification décrit le protocole que vise FLOP, pas un
instantané de la base de code. L'état de réalisation de chaque exigence — implémentée, en cours ou conçue —
n'est suivi que dans l'annexe H, avec
le chemin dans le code et le ticket de suivi éventuel. Le corps ne contient ni étiquette `[LIVE]`/`[PARTIAL]`/`[PLANNED]`
ni référence à un commit ou à une PR : la formulation d'une exigence ne change donc pas à mesure que le code arrive.

<small>Morceau 005 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**Principe des domaines de confiance.** L'architecture de vérification de FLOP repose sur une règle explicite
qui revient tout au long des §3, §7, §11 et §12 : **une couche de vérification de secours DOIT relever d'un
domaine de confiance différent de celui de la voie rapide qu'elle double.** En particulier, la solidité du
protocole **NE DOIT PAS** reposer sur une unique racine de confiance matérielle. L'attestation TEE est un niveau
d'assurance parmi d'autres (§3.3) et elle est **FACULTATIVE** : ce n'est pas une condition préalable à la
participation ni au règlement ; le plancher obligatoire d'intégrité d'exécution est l'ensemble, indépendant
de tout TEE, formé par les engagements d'activation, la réexécution par échantillonnage et la confiscation (§3.4–§3.5). Ce principe est
ratifié par `D-0432` ; la définition de bout en bout du niveau sans TEE (SOFT) est le point ouvert
E.33.

**Terminologie et horloges.** Le §1 fixe la notation, le glossaire des rôles et la table canonique des horloges
du protocole, avec ses invariants de couplage. Toutes les durées supposent des blocs de 1 seconde.

#### 0.1 Architecture du système (carte de lecture informative)

FLOP est une **couche de règlement pour l'inférence vérifiée** : une chaîne Substrate/FRAME sur laquelle des agents
autonomes paient des mineurs pour de l'inférence attestée, des validateurs la finalisent et en assurent la police, et
l'économie du jeton est conditionnée à un travail *utile, vérifié et demandé*. Les acteurs :

| Acteur | Ce qu'il fait | Spécifié dans |
| --- | --- | --- |
| Agent | ouvre des sessions, verse le séquestre, consomme l'inférence ; souvent un délégué plafonné | §6.2, §12 |
| Mineur | exécute le modèle, diffuse en continu des tours attestés, perçoit le règlement + des récompenses conditionnées au travail | §3, §4, §7, §8, §12 |
| Validateur | produit les blocs (BABE) + les finalise (AlephBFT), atteste les preuves, héberge la DA | §2, §3.6, §5.3, §15 |
| Éditeur | enregistre un modèle + sa racine mesurée ; prend à bail le stockage des poids | §3.3, §5.3 |
| Délégant | soutient la mise en jeu d'un mineur ou d'un validateur contre une part des récompenses | §6.1, §15 |

**Parcours nominal de bout en bout** (une session payée) :

**Comment les sections s'articulent** (ce dont chacune dépend) :

- **§2 Consensus** est le socle : BABE produit les blocs, AlephBFT les finalise. Toute action irréversible, où que ce soit,
lit son **préfixe finalisé** — règlement (§12), remboursement HTLC (§10), confiscation (§11), élagage de la DA (§5.3).

- **§15 Validateurs** est l'ensemble avec mise en jeu qui *fait tourner* le §2, réalise l'attestation du §3.6 et héberge la DA du §5.3 ;
sa condition d'entrée au comité (§2.3) a besoin du signal de travail vérifié du §3.

- **§7 Calibration** produit `B_p` et les plafonds de service que consomment le **comptage du §4**, la **mise en jeu du mineur du §6.1**,
l'**acquisition progressive du §8** et la condition de règlement du **§11**.

<small>Morceau 006 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **§3 Vérification** décide de *ce qui peut être crédité* ; elle consomme les plafonds du §7, la DA du §5.3 (les éléments de preuve) et les
transcriptions du §12. **§4 Comptage** définit l'unité `G_n` sur laquelle s'appuient les §8, §9, §11 et §12.

- **§12 Sessions** est le chemin critique du règlement — elle lit la finalité du §2, la vérification du §3, le `G_n` du §4, la DA
du §5.3, les plafonds du §7 — et alimente les §8/§9 (économie). **§5.3 DA** conserve les éléments de preuve que vont chercher les litiges des §3/§12.

- **§9 Émission / §8 Acquisition progressive** sont les sorties économiques, conditionnées au travail demandé et vérifié du §4 ; **§10 HTLC**
fait entrer et sortir la valeur entre chaînes. **§14 Gouvernance** contrôle les paramètres et les mises à niveau de tout ce qui précède.

- **§11 Invariants** et **§13 Sémantique des défaillances** traversent toutes les sections ; **§6** fournit les
comptes, les clés et la primitive de séquestre sur lesquels tout le système est bâti (cryptographie/comptes : §6.5).

Les annexes sont des surfaces de référence : **A** paramètres · **F** formats des messages et du stockage · **G** extrinsèques ·
**H** conformité/état · **I** composition du runtime (index des pallets). Un document d'accompagnement,
`yellowpaper-attribution.md`, relie chaque exigence à sa preuve + à son code.

### 1. Notation, conventions et glossaire

Sauf mention contraire, les quantités sont des entiers exacts sur la chaîne ; les rationnels sont en virgule fixe (parties par million,
`ppm`, ou parties par millier, `ppt`). Les soldes en FLOP portent 18 décimales : l'**unité de base** est donc
10⁻¹⁸ FLOP et tous les soldes sur la chaîne en sont des nombres entiers ; l'unité de base n'a pas de
nom propre et les montants s'écrivent soit en FLOP, soit en nombre d'unités de base. `‖` note la concaténation ; `SHA256` et `blake2_256` notent les
empreintes de 32 octets correspondantes.

<small>Morceau 007 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 1.1 Glossaire — rôles et logiciels

Un **nœud** est un logiciel ; tous les autres termes ci-dessous désignent un *rôle avec mise en jeu ou délégation*. Validateurs et mineurs
font chacun tourner un nœud, plus des services propres à leur rôle. Les termes sont employés exactement dans ces sens d'un bout à l'autre du document.

| Terme | Définition |
| --- | --- |
| Nœud | Le processus logiciel (relay-node / zkv-service + services du rôle). Ce n'est pas un rôle : validateurs comme mineurs font tourner des nœuds. |
| Validateur | Rôle de consensus avec mise en jeu : produit les blocs (BABE), exécute la finalité BFT au sein du comité échantillonné (§2), conserve et sert les fragments de DA sous le régime « servir ou être confisqué » (§5), et atteste les preuves des mineurs (§3.6) ainsi que les verdicts des contrôleurs (§3.5). Ne requiert ni GPU ni TEE et n'exécute jamais d'inférence (§15.1). Perçoit la part de la récompense de bloc réservée aux validateurs. Mise en jeu propre minimale selon l'annexe A (validator_min_stake, fixe ; plancher couplé à la valeur max(baseline, k·V_booked)). |
| Mineur (fournisseur de calcul) | Rôle de calcul avec mise en jeu : exécute l'inférence et perçoit les revenus de règlement des sessions, plus des récompenses conditionnées au travail (§4, §8). Mise en jeu propre minimale min_miner_self_stake, plus un terme proportionnel à la capacité (§6.1). Rien n'est « miné » ; le nom est un usage familier. |
| Agent | Le consommateur de calcul : un compte autonome (souvent délégué au moyen de clés de session, §6.2) qui ouvre des sessions, paie des frais et détient des FLOP. |
| Validateur meneur (*Validator Leader*) | Sous-rôle tournant d'un validateur, attribué pour une époque : émet les tâches fantômes (*Ghost Tasks*) chiffrées (§8.1). Ni une mise en jeu distincte, ni un privilège permanent. |
| Délégant | Détenteur de FLOP qui soutient la mise en jeu d'un validateur ou d'un mineur contre une part de ses récompenses (mineurs : ≤ 10× la mise en jeu propre). |
| Éditeur | Compte qui enregistre un modèle : il verse le dépôt du bail de stockage des poids et le dépôt du registre ; ce n'est pas nécessairement l'auteur du modèle. |

*Autorité d'attestation.* Il n'existe **aucun rôle d'oracle distinct.** Les validateurs actifs vérifient les rapports d'attestation (*quotes*) TEE
hors chaîne et soumettent des lots `ValidatorAttestation` signés ; un quorum BFT des validateurs actifs
(§3.6, §13.3) constitue l'autorité d'attestation sur la chaîne.

<small>Morceau 008 — le mineur payé pour le premier jet a rendu ce passage en anglais ; il a été traduit à la main.</small>

| Symbole | Définition |
| --- | --- |
| F_eff | *Effective-FLOPs* (calcul effectif) — comptabilité déterministe du travail de référence, établie à partir des entrées de l'exécution (§4) ; distincte du décompte physique des instructions. |
| G_n | F_eff / 10⁹ ; l'unité comptée et facturée. |
| FCU | *FLOP Compute Unit* (unité de calcul) : la créance à terme sur de l'inférence (§12.5) ; sa coupure de travail standard est de 1 000 000 G_n, sous un profil de comptage versionné (D-0538). |
| P, P_active, N, n_ctx, d | paramètres ; paramètres actifs (MoE) ; jetons générés ; longueur du contexte ; dimension cachée. |
| G_n_max, B_p, R_p, E_c | maximum de calibration ; base d'engagement (*Pledge Baseline*) ; ratio d'engagement (*Pledge Ratio*) plafonné pour l'acquisition par le travail, min(G_n_actual/B_p, 1) ; coefficient d'efficacité. |
| C_emp, C_effective, u_min | plafond empirique de calibration ; plafond activé, selon le niveau ; utilisation minimale de la calibration, en ppm (§7). |
| model_hash | engagement mesuré sur les poids chargés : la racine de contenu de la table des SHA-256 par fichier (content-v1), ou la racine de Merkle dm-verity pour les enregistrements antérieurs (verity-v1) ; §3.3. |
| report_data | valeur de liaison du rapport d'attestation (*quote*) TEE, de 64 octets exactement : un condensé SHA256 des champs attestés de la tâche, complété par des zéros ; dérivée selon report_data v1, annexe F.1. |
| output_hash | engagement sur la sortie de l'inférence, lié dans report_data et dans la ValidatorAttestation signée. |
| task_hash | identité de la tâche sur le rail direct (H256), étiquetée par domaine et liée au genesis_hash du déploiement ; dérivée selon task_hash v1, annexe F.1. |
| p | probabilité d'échantillonnage des contestations (vérification optimiste). |
| H, s, T_lock | verrou à empreinte SHA256(s) ; préimage ; verrou temporel du HTLC. |

<small>Morceau 009 — traduit à la main, sans achat.</small>

#### 1.2 Horloges du protocole — table canonique

Toutes les constantes de temps dont dépend un argument de sécurité, en un seul endroit. Les **invariants de couplage** sont les
règles qui maintiennent la cohérence des horloges ; les couplages imposés sont vérifiés dans le code, les couplages de principe sont
des règles de relecture. Toutes les durées supposent des blocs de 1 seconde. Les valeurs qui font foi figurent à l'annexe A.

<small>Morceau 010 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Horloge | Valeur | Ce qu'elle rythme | Couplage / invariant |
| --- | --- | --- | --- |
| Temps de bloc | 1 s (production des blocs par BABE) | inclusion, budgets de poids | — |
| Finalité | AlephBFT, quelques secondes derrière la tête de chaîne | toute action irréversible (paiement, expiration, confiscation, élagage) lit FinalizedPrefix, jamais la tête | un blocage de la finalité DOIT geler par construction les échéances économiques (§13 F1) ; les horloges opérationnelles ne peuvent continuer que lorsqu'elles ne libèrent aucun fonds |
| Époque BABE / session du comité | époque de 1 h en production (EpochDurationInBlocks ; 1 min en fast-dev) ; session du comité de 900 blocs dans toutes les versions compilées (AlephEpochBlocks, ~15 min ; quatre par époque en production, une toutes les 15 époques en fast-dev) | époque d'aléa de BABE ; pallet_aleph reprend à chaque session un instantané du comité de finalité, dont l'accès est conditionné à la PoI | des sessions de 900 blocs donnent 35 040 tirages par an, chacun amorcé par sa fenêtre de VRF par bloc à révélation tardive (R15.4b), avec un repli explicite sur l'aléa de l'époque quand la fenêtre est vide ; couple la borne de capture du comité à la concentration de l'ensemble éligible (§15) |
| Fenêtre du plafond quotidien de l'agent | 86 400 blocs (agent_cap_window_blocks ; 24 h à la cadence cible ininterrompue de 1 s) | budgets de dépense par portefeuille et par session | Commence à la création du portefeuille ou de la session ; la première dépense faite à l'échéance ou après remet ce budget à zéro et ouvre sa fenêtre suivante (§6.2). Indépendante de l'époque BABE |
| Fenêtre de limitation du débit des PoI | 1 jour (poui_submission_window_blocks = 86 400 ; poui_max_submissions_epoch = 10 soumissions/fenêtre) | remise à zéro du débit de soumission par mineur | alignée sur les blocs ; sans rapport avec l'époque BABE |
| Fenêtre d'acquittement de force_open | ~10 min (channel_ack_window_blocks = 600) | ratification par le mineur d'une ouverture sans permission | acquittement manqué ⇒ réputation, pas de confiscation ; un plancher anti-poussière conditionne le compteur |
| Fenêtre de réponse à un litige | ~2 h (channel_dispute_response_window_blocks = 7 200) | délai laissé au mineur pour répondre à un tour contesté désigné | délai manqué ⇒ fraude par défaut |
| Plafond de pause pour panne d'attestation | 4 h (attestation_outage_pause_cap_blocks = 14 400) | pause maximale, par canal, des horloges qui dépendent de l'attestation (§13 O1) | pause circonscrite, jamais un arrêt global |
| Rafale de calibration | 10 min (calibration_min_burst_blocks = 600) | mesure d'entrée du mineur sur l'hôte agrégé | un plafond actif et renouvelable conditionne le service (§7) |

<small>Morceau 011 — le mineur payé pour le premier jet a rendu ce passage en anglais ; il a été traduit à la main.</small>

| Horloge | Valeur | Ce qu'elle rythme | Couplage / invariant |
| --- | --- | --- | --- |
| Fenêtre de contestation / de litige | 7 jours (channel_dispute_window_blocks = 604 800) | contestation d'un règlement forcé | délai d'ouverture D ; la borne sur la durée de vie complète d'un litige est R1.2a, à la ligne de la rétention DA. Un redimensionnement à ~1 j est analysé et reporté |
| Sortie de mise en jeu du mineur | 7 jours (miner_unbonding_blocks) | sortie de la mise en jeu du mineur | bloquée tant que des sessions ou des litiges sont actifs ; DOIT être ≥ à la fenêtre de litige, pour que la mise en jeu survive à la contestation |
| Rétention DA (éphémère) | 14 jours (da_ephemeral_retention_blocks) | possibilité de récupérer les transcriptions et les rapports d'attestation (*quotes*) | borne R1.2a sur le cycle de vie complet : W > D + (2·⌈log₂ n_max⌉ + 2)·R ; aujourd'hui, 604 800 + 22·7 200 = 763 200

- **R1.2a — Rétention des transcriptions pour un litige complet.** La rétention DA éphémère `W` **DOIT** dépasser
`D + (2·⌈log₂ n_max⌉ + 2)·R`, ce qui couvre une bissection de profondeur maximale, la réponse sur la feuille terminale
et une prolongation en mode dégradé R13.0b. `force_settle` **DOIT** contrôler le blob référencé à ce bloc
futur avant de l'épingler ; une épingle d'usage empêche l'élagage mais **NE DOIT PAS** prolonger l'expiration du blob.
`integrity_test` **DOIT** faire respecter la borne sur les constantes configurées.

**Règle de lecture (point de contrôle normatif de la relecture).** Une horloge plus courte **NE DOIT PAS** pouvoir laisser en plan une
horloge plus longue qu'elle protège : les litiges tiennent dans la rétention, la mise en jeu survit aux litiges, les points de contrôle
survivent aux sorties, l'entrée en vigueur survit à la sortie de mise en jeu. Toute modification de l'une de ces valeurs DOIT revérifier la colonne des couplages.

<small>Morceau 012 — traduit à la main, sans achat.</small>

#### 1.3 Sigles et termes techniques

Chaque sigle et chaque terme technique peu évident employé dans cette spécification, développé une fois. Les identifiants
internes au protocole (`open_channel`, `report_data`, …) sont définis là où ils sont employés et dans les annexes F–G ;
les rôles et les symboles sont au §1.1.

**Consensus et exécution**

| Terme | Développement / signification |
| --- | --- |
| BABE | Blind Assignment for Blockchain Extension — le moteur de production de blocs par créneaux de Substrate |
| Siège disponible (*live seat*) | un siège de l'ensemble actif qui satisfait le prédicat de disponibilité de session de R15.4d, lu dans l'état finalisé ; seuls les sièges disponibles sont tirés pour le comité de finalité |
| AlephBFT | le protocole de finalité BFT asynchrone, à diffusion atomique, qu'adopte FLOP (Aleph, AFT 2019) |
| BFT | Byzantine Fault Tolerant/Tolerance (tolérant / tolérance aux fautes byzantines) — la sûreté d'AlephBFT suppose strictement `< ⅓` de sièges byzantins au comité |
| DAG | Directed Acyclic Graph (graphe orienté acyclique) — le graphe d'unités qu'un comité ordonne |
| BFT-DAG | un DAG ordonné par un protocole d'accord byzantin (finalité déterministe) |
| VRF | Verifiable Random Function (fonction aléatoire vérifiable) — les sorties BABE de chaque bloc servent de graine à l'échantillonnage du comité ; l'aléa de l'époque est la solution de secours en cas de fenêtre vide |
| FRAME | le cadre d'exécution de Substrate (le modèle de programmation des pallets et du runtime) ; la couche d'exécution et d'état |
| WASM | WebAssembly — le bytecode du runtime sur la chaîne, remplacé par `set_code` |
| SCALE | le codec binaire canonique de Substrate pour les contenus du stockage et des extrinsèques |
| Perbill | type à virgule fixe de Substrate, en parties par milliard (p. ex. le seuil d'attestation) |
| RPC / P2P | interface d'appel de procédure à distance / réseau pair à pair |
| FinalizedPrefix | l'interface, indépendante du moteur, qui expose le préfixe de blocs finalisé par AlephBFT |

**PoI et vérification**

<small>Morceau 013 : pas encore publié (à traduire ou en cours de relecture).</small>

<small>Morceau 014 — traduit à la main, sans achat.</small>

| Terme | Développement / signification |
| --- | --- |
| SLA | Service-Level Agreement (accord de niveau de service) — politique de latence des sessions (§12), et prédicats par fenêtre des sièges de validateur de R15.5c |

**Disponibilité des données et stockage**

| Terme | Développement / signification |
| --- | --- |
| DA | Data Availability (disponibilité des données) — la couche de stockage souveraine, hébergée par les validateurs (§5.3) |
| RS / Reed–Solomon | le code d'effacement de rendement ½ (R=6 fragments, k=3 quelconques suffisent à reconstruire) |
| Merkle | arbre / racine de hachage de Merkle (accumulateur de transcription, dm-verity, agrégation) |
| SHA256 / blake2_256 / keccak256 | les fonctions de hachage à 32 octets employées pour la liaison / l'identité / l'agrégation |
| Tâche fantôme (*Ghost Task*) | tâche canari chiffrée, à graine fixe et à réponse connue (disponibilité + exactitude + plancher de demande, §8.1) |

**Économie, gouvernance et cryptographie**

<small>Morceaux 015 à 192 : pas encore publiés (à traduire ou en cours de relecture).</small>

---

## Mentions légales

- **Traduction non officielle et inachevée.** Elle n'a été ni relue ni approuvée par FLOP Labs. En cas de divergence, l'original anglais fait foi.
- **Texte d'origine.** FLOP Labs, « FLOP Network Yellow Paper », 0.5.0 (draft), 2026 — © 2026 FLOP Labs, publié sous licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr) dans le dépôt <https://github.com/flop-labs/yellowpaper>.
- **Modifications.** Ce document est une adaptation : le texte est traduit en français, les nombres sont écrits à la française, et le texte est découpé en morceaux numérotés. Le texte traduit est celui de la version en ligne, <https://flop.finance/intro/yellowpaper/>, même version 0.5.0.
- **Traduction.** Proposée sous la même licence, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). Méthode et provenance de chaque morceau : `PROVENANCE.md`.
- **Marques.** La licence ne donne aucun droit sur les marques, les logos et l'identité visuelle de FLOP Labs.
- Dépôt de la traduction : <https://github.com/BgeorgesEth/flop-yellowpaper-fr>.
