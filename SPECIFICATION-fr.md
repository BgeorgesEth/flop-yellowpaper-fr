# Spécification du protocole FLOP — traduction française en cours

> **Traduction non officielle**, ni relue ni approuvée par FLOP Labs. En cas de divergence, **l'original anglais fait foi**. **Traduction inachevée : 37 morceaux relus sur 192 — 10 146 mots de l'original sur 55 612, soit 18,2 %.** Seuls les morceaux relus figurent ici, dans l'ordre de l'original ; les passages manquants sont signalés. Pour la plupart des morceaux, le premier jet est acheté à un mineur du testnet FLOP, puis contrôlé, relu et corrigé ; les plus courts sont traduits directement. Le détail, morceau par morceau, est dans `PROVENANCE.md`. Les mentions légales sont en fin de document.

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

<small>Morceau 013 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Terme | Développement / signification |
| --- | --- |
| PoI | Proof of Inference (preuve d'inférence) — le mécanisme de vérification du travail et de récompense de FLOP |
| TEE | Trusted Execution Environment (environnement d'exécution de confiance) — exécution confidentielle isolée par le matériel (niveau HARD facultatif, §3.3) |
| CC | Confidential Computing (informatique confidentielle) — le mode CC des GPU NVIDIA (chiffrement de la VRAM + attestation) |
| CVM | Confidential Virtual Machine (machine virtuelle confidentielle) — la machine virtuelle hôte attestée |
| TDX | Intel Trust Domain Extensions — le TEE du processeur hôte |
| DCAP | Data Center Attestation Primitives — la pile d'Intel pour la vérification des rapports d'attestation (dcap-qvl = sa bibliothèque de vérification) |
| dstack | la pile d'attestation et de vérification d'informatique confidentielle que le runtime utilise sur la chaîne |
| MRTD / RTMR | Measurement of Root of Trust for Domain (mesure de la racine de confiance du domaine) / Runtime Measurement Registers (registres de mesure à l'exécution, RTMR0–3) dans un rapport d'attestation TDX |
| dm-verity | cible d'intégrité des blocs du device-mapper de Linux ; sa racine de Merkle est le model_hash mesuré de verity-v1 (§3.3) |
| EROFS | Enhanced Read-Only File System — l'image de poids compactée, en lecture seule, que protège dm-verity |
| VRAM | mémoire vidéo du GPU (chiffrée en mode CC) |
| TOPLOC | le schéma de vérification par engagements d'activation (arXiv:2501.16007) ; le plancher obligatoire du niveau 2 |
| RA-TLS | Remote-Attestation TLS (TLS à attestation distante) — le transport attesté qui lie une session à une clé d'enclave |
| ZK / zkVerify | preuves à divulgation nulle de connaissance (*Zero-Knowledge*) / la couche d'agrégation des preuves de règlement (vérificateurs Groth16/PLONK/STARK/RISC0/EZKL) |
| GEMM | General Matrix Multiply (produit matriciel général) — la feuille réexécutée dans les litiges soumis au contrôle ponctuel de Freivalds |
| Freivalds | la vérification probabiliste en O(n²) d'un produit matriciel, due à Freivalds |
| KAT | Known-Answer Test (test à réponse connue) — il cale le moteur de comptage des opérations sur des décomptes analytiques |
| SDC | Silent Data Corruption (corruption silencieuse des données) — erreurs de calcul matérielles non détectées (une signature de dérive) |
| MLPerf | la suite de bancs d'essai d'apprentissage automatique de référence dans l'industrie (la référence du plafond de plausibilité) |
| CUPTI / DCGM / nvml | compteurs de NVIDIA — profilage CUDA / gestionnaire de GPU de centre de données / bibliothèque de gestion — lus dans l'enclave |
| MoE | Mixture of Experts (mélange d'experts) — modèles facturés sur leurs paramètres actifs |
| LLM | Large Language Model (grand modèle de langage) |
| QKV / FFN | projections Query/Key/Value (requête/clé/valeur) de l'attention / Feed-Forward Network (réseau à propagation avant) du transformeur (termes du comptage des opérations) |
| FP16 / INT8 / INT4 | précisions numériques : virgule flottante sur 16 bits / entiers sur 8 / 4 bits |
| SKU | Stock-Keeping Unit (référence d'article) — ici, un modèle précis de GPU attesté (le plafond du niveau HARD) |
| EWMA | Exponentially-Weighted Moving Average (moyenne mobile à pondération exponentielle) — la ligne de base de la dérive et de la latence |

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

<small>Morceau 015 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Terme | Développement / signification |
| --- | --- |
| Ère T | Testnet public incitatif, jusqu'à l'instantané de conversion ratifié par la gouvernance ; son FLOP n'a aucune valeur sur le mainnet. |
| Ère 0 | Ère d'émission de la genèse du mainnet, qui commence après l'instantané de conversion de l'ère T. |
| VFY | n'est pas une unité de FLOP — c'est le nom d'une constante du runtime égale à un jeton entier (VFY = 10¹⁸ unités de base), héritée du runtime zkVerify sur lequel FLOP est construit. Elle n'apparaît que là où l'annexe A reproduit un littéral du code ; les montants du protocole sont libellés en FLOP ou en unités de base, jamais en VFY |
| HTLC | Hashed Timelock Contract (contrat à verrou temporel et à empreinte) — la primitive d'échange atomique (§10) ; MAD-HTLC est le modèle d'attaque par corruption au moyen des frais |
| MEV | Maximal Extractable Value (valeur maximale extractible) — extraction de valeur par l'ordonnancement ou le choix du moment (ici, la MEV sur le calcul) |
| FIP | FLOP Improvement Proposal (proposition d'amélioration du protocole) — un document de conception numéroté, hors chaîne, lié à un référendum |
| OpenGov | le cadre de gouvernance sur la chaîne de Substrate/Polkadot, qu'adopte FLOP |
| MADR | Markdown Architectural Decision Record — le format du journal des décisions D-04xx |
| FOCIL | Fork-Choice-enforced Inclusion Lists (listes d'inclusion imposées par le choix de fourche, EIP-7805) — l'approche anti-censure retenue pour V6 |
| TUF | The Update Framework — le modèle de provenance de la chaîne d'approvisionnement pour la publication des modèles (P3) |
| TWAP / BOM / EV | Time-Weighted Average Price (prix moyen pondéré par le temps) / Bill of Materials (nomenclature) / Expected Value (espérance) |
| AEAD | Authenticated Encryption with Associated Data (chiffrement authentifié avec données associées) — chiffre le contenu et authentifie le contexte qui lui est lié |
| PaidObject | Objet applicatif opaque et immuable, destiné à du contenu chiffré par le client, écrit dans une réservation de capacité financée et inscrit dans le manifeste d'espace de noms du groupe de fournisseurs, et non sur la chaîne (§5.4) |
| Réservation de capacité | Engagement financé, à durée fixe, d'octets encodés réservés auprès d'un ensemble de fournisseurs attribué par le protocole, au tarif d'époque ; une par payeur, qui contient de nombreux espaces de noms ; les objets payés y sont écrits et les objets supprimés y libèrent de la place (§5.4) ; distincte de la réservation de capacité de calcul par identité du §12.2 |
| Tarif d'époque | L'unique vecteur de prix par époque (loyer par octet encodé et par bloc, mise en place par écriture, récupération par octet, frais de requête), fixé par la médiane, pondérée par la mise en jeu, des votes des validateurs qui déclarent de la capacité, dans la limite d'un pas borné (§5.4) |
| Tête de mémoire | Pointeur modifiable et finalisé vers une version immuable d'un objet payé, mis à jour par comparaison et échange (*compare-and-swap*) |

<small>Morceau 016 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Terme | Développement / signification |
| --- | --- |
| Voie de service | ServiceLane : le séquestre par fournisseur qu'un payeur finance au titre d'une réservation de capacité ; il paie les frais de mise en place et la récupération, et se débloque par des bons cumulatifs signés par le payeur ou par son délégué (§5.4) |
| UCAN | User-Controlled Authorization Networks (réseaux d'autorisation contrôlés par l'utilisateur) — le modèle de capacités atténuables (future couche du §6.4) |
| PQ | Post-Quantum (post-quantique) — cryptographie hors périmètre tant qu'aucune primitive PQ ne figure sur la feuille de route (§12.4) |
| sr25519 / ed25519 / secp256k1 | schémas de signature (respectivement chaîne / NEAR / Bitcoin-NEAR-MPC) |
| SS58 | le format d'adresse de compte de Substrate (flop_account = SS58(derived_pubkey)) |
| NEP-141 | la norme de jeton fongible de NEAR (les actifs passés par un pont se règlent par le même HTLC) |
| MPC / MITM / P2SH | Multi-Party Computation (calcul multipartite) / Man-in-the-Middle (attaque de l'intercepteur) / Pay-to-Script-Hash de Bitcoin |

**Cadres de modélisation des menaces (cités, non définis ici) :** OWASP Agentic Top-10, ATFAA, STRIDE et
MITRE ATLAS sont des catalogues externes cités au §12.3.

### 2. Consensus

Le consensus de FLOP est un **BFT-DAG (de la classe AlephBFT)** sous le runtime Substrate/FRAME. Un échantillonneur
uniforme sur les sièges disponibles, dont l'accès est conditionné à la PoI, sélectionne des identités de comité distinctes ; une fois sélectionnées, ces identités participent à
AlephBFT en tant que **sièges** du comité. **BABE produit les blocs ; AlephBFT les finalise** — GRANDPA
(le dispositif de finalité par défaut de Substrate) n'est pas utilisé. Le créneau d'une seconde de BABE est fixe ; aucun profil de latence de finalité
ni de débit n'est spécifié tant que E.46 n'a pas été mesuré sous une charge de travail et une topologie divulguées.

<small>Morceau 017 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 2.1 Exigences

- **R2.1 — Production des blocs.** Les blocs **DOIVENT** être produits par BABE à un intervalle fixe de **1 s**.

- **R2.2 — Finalité.** Un bloc **DOIT** n'être tenu pour irréversible qu'une fois compris dans le préfixe
finalisé par AlephBFT. Toute action qui libère des fonds, fait expirer, confisque ou élague **DOIT** lire le
préfixe finalisé par `hp_consensus::FinalizedPrefix` (adossé à AlephBFT au travers de
`pallet_aleph::LastFinalized`), jamais la tête de chaîne.

- **R2.3 — Tolérance byzantine.** La sûreté d'AlephBFT **DOIT** être évaluée par rapport aux **sièges**
byzantins du comité, parce que les membres sélectionnés signent avec un poids de vote égal. La prémisse de sûreté **DOIT** être
strictement moins d'un tiers de sièges byzantins : `3f < n`, où `f` est le nombre de sièges byzantins et `n`
la taille réalisée du comité. La fraction de mise en jeu de l'ensemble éligible ou du comité réalisé **NE DOIT PAS** remplacer
cette borne sur les sièges.

- **R2.4 — Accès au comité.** L'appartenance au comité de finalité **DOIT** être restreinte à l'ensemble dont l'accès est conditionné à la PoI :
une mise en jeu au moins égale au minimum effectif, une tâche de vérification récente et acceptée (R15.4c), **et** le
prédicat de disponibilité de session (R15.4d) (`hp_consensus::select_committee` ; §2.3, §15.4). L'éligibilité **NE DOIT PAS** exiger du validateur qu'il
exécute de l'inférence, produise des preuves PoI ou détienne un GPU ou un TEE. Une exception d'amorçage ou un
profil de taille minimale sûre **DOIT** être ratifié avant que ce mode puisse se déclarer conforme (E.42).

- **R2.5 — Taille du comité.** Le comité qui finalise **DOIT** être un échantillon aléatoire uniforme de
`finality_committee_size` sièges distincts, tirés sans remise
parmi les sièges éligibles disponibles, avec la graine prévue par R15.4b (§15.4). Chaque siège a le même poids dans le tirage ;
la mise en jeu **NE DOIT PAS** le pondérer.

- **R2.6 — Isolation du moteur.** Les pallets qui supposent la finalité **DOIVENT** ne dépendre que de
l'interface `hp_consensus::FinalizedPrefix`, afin que le moteur de finalité puisse être remplacé sans y
toucher. FRAME **DOIT** rester l'unique couche d'exécution et d'état.

- **R2.7 — Budget d'octets.** Un profil de débit et de finalité revendiqué **DOIT** indiquer les budgets d'octets et
de poids qu'il admet, et les valider sous une charge de travail et une topologie de réseau divulguées (§5.2, E.46).

<small>Morceau 018 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 2.2 Paramètres cibles

| Paramètre | Valeur |
| --- | --- |
| Intervalle de bloc | 1 seconde (fixe) |
| Finalité | BFT déterministe une fois l'ordre établi ; pas de cible de latence (AlephBFT ; BABE produit des blocs de 1 s) |
| Tolérance byzantine | strictement Le plafond de 100 du comité découle des coûts. Au plancher d'origine de 1,5 FLOP, le pool de récompense des validateurs
faisait vivre ~112 validateurs sur matériel dédié, et c'est à cette mesure que le plafond de 100 a été dimensionné. D-0436 a doublé le
plancher à 3 FLOP/bloc, si bien que ce pool en fait désormais vivre **~224** : le plafond se situe à peu près 2,2x en deçà de la
limite plutôt qu'à son niveau, et le coût des validateurs n'est plus la contrainte déterminante pour la taille du comité.
L'analyse de capture est paramétrée par la taille réalisée du comité ; une borne `N=100` **NE DOIT PAS** être appliquée à
un comité de taille insuffisante. L'amorçage et le comportement à la taille minimale sûre relèvent de E.42.

#### 2.3 Sûreté — les trois sous-preuves

La PoI conditionne la production à **la mise en jeu + un travail utile vérifié**, et non à la puissance de hachage, si bien qu'un théorème de
sûreté à la Nakamoto, fondé sur la chaîne la plus longue, ne s'applique pas et qu'on **NE DOIT PAS** s'y fier. La sûreté se décompose à la place en trois
sous-preuves indépendantes, chacune dans son propre domaine de confiance :

- **Coût Sybil du comité.** Une identité du comité ne coûte que la mise en jeu de validateur, sans terme de matériel,
de calibration ni de tâche fantôme (*Ghost Task*) : l'éligibilité, c'est une mise en jeu supérieure ou égale à `effective_minimum_stake()` (dont
la valeur de référence est `validator_min_stake`) plus une tâche de vérification récente et acceptée
(R15.4c), et cette tâche est une condition d'éligibilité, pas un coût. Les mises en jeu des validateurs et des mineurs sont
uniquement des mises en jeu propres (la mise en jeu déléguée par des tiers est interdite). La mise en jeu parrainée (E.32) peut compter
pour atteindre ce plancher, mais seule la mise en jeu propre compte comme capital Sybil d'une identité : le soutien d'un parrain n'a
besoin ni d'appartenir à l'opérateur ni d'être distinct d'une identité à l'autre. Le coût de `k` identités est
donc la somme de leurs mises en jeu propres, et non `k · effective_minimum_stake()`. Lorsqu'une caution déposée par un parrain
compte comme mise en jeu propre (R6.1a), le coût des identités parrainées est le capital du parrain et
repose sur l'admission des opérateurs par ce parrain. E.42
doit borner cette mise en jeu propre et la relier, ainsi que l'échantillonnage implémenté, à la prémisse des sièges honnêtes de
(2) ; un mode qui attribue un siège à des identités sans tâche récente est une exception au titre de E.42. `MaxSlotsPerEntity` est
autodéclaré et n'est pas un coût Sybil. L'annexe H consigne les points sur lesquels le runtime déployé s'écarte de
ce modèle.

<small>Morceau 019 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **Sûreté de l'ordonnancement BFT avec des sièges honnêtes.** Avec `< ⅓` de sièges byzantins au comité, la diffusion atomique
d'AlephBFT fournit son résultat d'accord et d'ordre total (repris d'AlephBFT ; il n'est pas redémontré ici).
La condition de PoI et de mise en jeu restreint l'éligibilité mais n'établit pas à elle seule cette prémisse sur les sièges réalisés.

- **Intégrité de la vérification.** L'éligibilité au comité exige une *tâche de vérification acceptée* récente
(R15.4c — attester, trancher, auditer ; jamais produire des preuves), et les récompenses comme le règlement sont
conditionnés à la pile de vérification à niveaux (§3). Sous réserve que la condition d'accès et le
pont de vérification soient réellement appliqués (E.42–E.44, E.52), cela limite l'éligibilité fondée sur la seule mise en jeu et
le crédit de récompense non vérifié. Cela ne prouve pas un comportement de consensus honnête.

Le pont probabiliste entre la composition de l'ensemble éligible et la prémisse sur les sièges réalisés n'est pas résolu
(E.42). R15.4a spécifie un tirage uniforme et sans remise parmi
des sièges disponibles égaux, de sorte que la mise en jeu ne pondère pas la probabilité de sélection d'un siège ; la capture dépend alors
du nombre de sièges byzantins dans l'ensemble disponible, et non de la mise en jeu totale de l'attaquant. `SelectionTailDominated`,
dans le modèle Lean, est une hypothèse explicite, et non un théorème sur un quelconque échantillonneur déployé. L'analyse de la capture
doit modéliser les identités réellement éligibles, le tirage sans remise, le fractionnement d'identité, les petits
ensembles éligibles, la répétition des époques et l'influence sur la graine.

#### 2.4 Modèle Sybil — identités de mineur et de contrôleur

Pour les mineurs, et pour les identités de mineur calibrées qui servent de contrôleurs, l'éligibilité est conditionnée à
**la mise en jeu + du matériel attesté** (et non à la puissance de hachage). Un Sybil, ce sont *de nombreuses identités* qui cherchent un surcroît de récompense
ou de poids de sélection, ou à esquiver les pénalités. Le coût par identité de mineur ou de contrôleur est un **triple rempart** :

```
Sybil cost(N miner/checker identities) = N · (stake bond ≥ min_miner_self_stake)
+ N · (genuine attested silicon, where a HARD/TEE cap is claimed)
+ N · (accepted burst cap + background Ghost-Task exposure)
```

Attaques résiduelles sur les mineurs et les contrôleurs, et atténuations requises :

| Attaque | Atténuation (normative) |
| --- | --- |
| Fractionnement de la mise en jeu (plafonner la perte par identité) | confiscation par identité + plancher de mise en jeu propre min_miner_self_stake |
| Partage en temps du matériel (un seul appareil pour plusieurs identités) | l'identité DOIT être liée à une mesure d'appareil unique dans le rapport d'attestation (niveau HARD) et à la disponibilité par tâche fantôme chiffrée (§8.1) : un appareil partagé ne peut pas répondre à des contestations simultanées sur deux identités |
| Collusion / pools de copie de poids | réexécution indépendante (§3.5) ; ne récompenser que la première attestation valide |

<small>Morceau 020 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

*Le terme TEE du triple rempart est décisif **pour le niveau HARD**, où une identité est liée à un appareil
attesté distinct. Une identité SOFT (sans TEE) est, elle, bornée par la mise en jeu + la calibration + l'exposition
au contrôle ponctuel ; son exclusion du plancher de demande par identité relève de E.33.*

#### Justification et sources (non normatif)

Le consensus est le BFT-DAG à mise en jeu qui a été ratifié (Q1 = D2). Le choix, parmi les DAG, porte sur le modèle de finalité :
GHOSTDAG achète du débit au prix d'une finalité probabiliste et d'une hypothèse de *puissance de hachage* honnête,
que la PoI supprime ; un BFT-DAG ordonne le DAG par un accord byzantin, de sorte que le préfixe validé est
irréversible dès sa validation, sous la prémisse de `< ⅓` de sièges byzantins. La mise en jeu régit l'éligibilité et le poids
d'échantillonnage, tandis que le vérificateur de signatures actuel compte les sièges ; ce sont des grandeurs distinctes. La
seule option DAG qui ait un précédent direct sous FRAME est Aleph Zero. L'ancien fork PoW-GHOSTDAG a été supprimé
(non intégré ; sa preuve de sûreté est caduque sous PoI). Art antérieur : la répartition « BABE produit / AlephBFT finalise »
est la résolution du dilemme disponibilité-finalité (Ebb-and-Flow, arXiv:2009.04987) ; AlephBFT
(arXiv:1908.05156 / 2312.14506) fournit un accord asynchrone en un nombre de tours constant en espérance ; BFT
déterministe dans un DAG de blocs (arXiv:2102.09594 ; Shoal++ arXiv:2405.20488 ; Lemonshark arXiv:2604.03974). La
décomposition est confirmée par des résultats montrant qu'une règle de la plus longue chaîne sans PoW peut ne pas être sûre
(arXiv:2505.14891) et que la PoUW d'optimisation hérite du besoin de majorité honnête de la PoW (arXiv:2405.19027) —
deux écueils évités en n'utilisant pas de règle de la plus longue chaîne.

<small>Morceau 021 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

Sous-preuves rédigées : `q14-sybil-cost-proof.md`,
`q14-bft-ordering-safety.md`,
`q14-useful-work-integrity.md` ; analyse des options
consensus-runtime-composition.md ; compte rendu d'implémentation
alephbft-integration-plan.md ; modèle de coût Sybil
`reference_sybil_mitigation.qnt`. Le pont de risque de
l'échantillonnage du comité est vérifié par machine dans
`FlopSpecs/CommitteeSampling.lean` ; sa borne
de queue est conditionnée à `SelectionTailDominated`.
L'argument fini d'intersection des quorums et d'absence de bifurcation des certificats est prouvé dans
`FlopSpecs/Consensus.lean` :
`Committee.quorum_inter_gt_third` et `FinalCtx.nonforking`. Pour le comité à sièges égaux d'AlephBFT,
on instancie la fonction de poids du modèle avec un poids de un par siège : la prémisse de faute est `3f < n` et un quorum
compte `3q > 2n` signataires distincts. Pour `n = 100`, cela autorise au plus 33 sièges byzantins et exige
67 signatures. La preuve suppose une finalisation certifiée par quorum et l'absence d'équivoque chez les honnêtes ; elle
n'établit ni la prémisse des sièges honnêtes de l'échantillonneur ni la vivacité du protocole en fonctionnement.
Éléments de relecture et contre-exemples :
prepublication-evidence.md. Énumération exacte de la population et
périmètre des tests de régression sur l'échantillonneur réel : committee-sampler-evidence.md.
L'échantillonneur actuel renvoie tous les membres de tout pool éligible non vide d'au plus 100 membres ; lorsqu'aucun validateur
actif ne satisfait à la fois le plancher de mise en jeu et la condition de récence (y compris lorsque tous les validateurs ayant un travail récent sont
sous le plancher), le runtime réessaie avec un ensemble fondé sur la seule mise en jeu. Ces modes relèvent de l'état
de l'implémentation, et non de preuves de sûreté ; l'annexe H et E.42 suivent l'écart de conformité.
Provenance : `D-0401`, `D-0501`
(prémisse du nombre de sièges et pont d'échantillonnage conditionnel). Statut :
annexe H.

<small>Morceau 022 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### 3. Preuve d'inférence — Architecture de vérification

La PoI répond à la question : *un mineur a-t-il exécuté l'inférence revendiquée (ce modèle, cette sortie) avec la
puissance de calcul revendiquée, ou en a-t-il simulé une moins coûteuse ?* Aucune primitive ne le fait à elle seule à bas coût ; FLOP emploie donc un **hybride à niveaux**
dont la règle centrale est que **la couche de secours occupe un domaine de confiance différent de celui de la voie rapide**
(§0). Prouver en ZK la passe avant est hors du périmètre : le coût du prouveur croît avec les FLOPs prouvés, avec un surcoût de 10³–10⁶× —
**prouver un contrôle peu coûteux, jamais la passe avant.**

#### 3.1 Exigences

- **R3.1 — Plancher d'intégrité de l'exécution (indépendant du TEE, obligatoire).** Toute session réglée **DOIT**
porter un engagement d'activation TOPLOC (§3.4) couvrant ses tours. L'absence d'une preuve requise **DOIT** faire échouer
le règlement, à échec fermé ; il n'existe aucune voie de règlement sans TOPLOC.

- **R3.2 — Le TEE est facultatif.** Une attestation TEE (§3.3) **PEUT** appuyer une session et, lorsqu'elle est présente,
relève son niveau d'assurance (HARD) et son plafond de valeur autorisé. La solidité du protocole **NE DOIT PAS** dépendre
de l'intégrité du TEE : si un rapport d'attestation (*quote*) TEE est falsifié ou si sa racine de confiance fait défaut, l'acceptation **DOIT** encore exiger
un mécanisme de secours appliqué de façon indépendante, assorti d'une borne d'erreur déclarée. Combiner des probabilités d'erreur marginales
par multiplication **DOIT** exiger un modèle d'indépendance conditionnelle justifié ; sans lui, deux
barrières appliquées ne soutiennent que la borne générale d'intersection `min(ε_tee, ε_fallback)`. Une classe de mineurs
non-TEE (SOFT) est un participant à part entière
(`D-0432` ; sa définition de bout en bout est le point ouvert
E.33).

- **R3.3 — Réexécution indépendante.** La sécurité face à une voie rapide compromise **DOIT** provenir d'une
réexécution optimiste dans un domaine de confiance différent (§3.5), avec une garantie recouvrable et une exposition
agrégée qui satisfont la condition de dissuasion `p_effective` énoncée (E.45).

- **R3.4 — Barrière de règlement.** Le crédit sur le rail direct de preuve PoI **DOIT** exiger un quorum BFT de
validateurs actifs distincts (§3.6) : `ceil(active_count × validator_attestation_threshold).max(1)`.

- **R3.5 — Liaison.** Une preuve ou attestation acceptée **DOIT** lier, au minimum, `task_hash`, le
`gn_weight` compté, le `model_hash` mesuré et l'`output_hash` ; une discordance sur l'un quelconque des champs liés **DOIT**
entraîner le rejet (`OutputHashMismatch` / discordance de racine).

- **R3.6 — Rejeu.** Chaque `task_hash` **DOIT** pouvoir être crédité au plus une fois (garde `ProcessedTasks`).

<small>Morceau 023 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 3.2 La pile de vérification

| Niveau | Ce qu'il apporte | Obligatoire ? |
| --- | --- | --- |
| 1 — Exécution déterministe attestée par TEE | environnement matériel authentique + liaison mesurée du modèle et des entrées-sorties ; ouvre le niveau d'assurance HARD et des plafonds de valeur plus élevés | Facultatif (R3.2) |
| 2 — Engagement d'activation TOPLOC | détection peu coûteuse d'une substitution de modèle, de prompt ou de précision sur les activations de préremplissage engagées ; la couverture des étapes de décodage est un point ouvert (E.43) | Requis pour toutes les sessions (R3.1) |
| 3 — Réexécution optimiste indépendante + confiscation / jeu de litige de session | la véritable défense contre une voie rapide compromise | Requis (R3.3) |
| 4 — Règlement sur la chaîne + agrégation ZK + quorum BFT des validateurs | finalisation succincte sous attestation décentralisée | Requis (R3.4) |

#### 3.3 Niveau 1 — Attestation TEE et mesure de `model_hash` (facultatif / niveau HARD)

Lorsqu'une session s'exécute en informatique confidentielle, NVIDIA CC (H100/H200/Blackwell) et une CVM
hôte Intel TDX attestent un appareil authentique, le mode CC et le chiffrement de la VRAM, ainsi que les mesures du micrologiciel et des RTMR ; le rapport d'attestation de l'hôte
(MRTD, RTMR0-3, `report_data`) est vérifié par DCAP / `dcap-qvl`. L'attestation prouve l'*environnement*,
**et non quel modèle a été exécuté** — elle ne remplace donc jamais le plancher des niveaux 2 et 3.

**Mesure de `model_hash`.** `model_hash` est un engagement *mesuré* sur les poids que charge un chargeur, et non
une somme de contrôle passée en paramètre. La chaîne stocke la racine attendue pour chaque `(model, precision)` dans
`pallet_model_registry`, sous la forme d'un `H256` opaque, et la compare par égalité ; rien sur la chaîne ne la
recalcule. L'empaqueteur reproductible est `[tools/modelpack]`.

- **R3.2a — Schémas de racine mesurée.** Un `model_hash` enregistré **DOIT** être la racine mesurée des
fichiers ordinaires du point de contrôle du modèle selon l'un des deux schémas suivants (formats d'octets à
l'annexe F.1) :
`content-v1` : la racine de contenu calculée sur la table `(path, SHA-256)` des fichiers. Les nouveaux enregistrements **DOIVENT**
utiliser `content-v1`.

- `verity-v1` : la racine de Merkle dm-verity (blocs de 4 KB) de l'image empaquetée. Un modèle enregistré sous
`verity-v1` conserve cette racine jusqu'à son réenregistrement.

- Une racine `content-v1` **PEUT** être calculée à partir de la table SHA-256 par fichier publiée par une source, à une
révision immuable, sans transférer les poids. Une entrée de fichier volumineux dépourvue de SHA-256 **DOIT**
être refusée : aucun autre condensé ne la remplace et aucun fichier n'est ignoré.

- La quantification modifie les octets, et donc la racine : chaque variante de précision est ainsi un
engagement distinct (ce qui concorde avec la détection de précision par TOPLOC).

<small>Morceau 024 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R3.2b — Chargement vérifié.** Toute partie qui charge des poids pour servir, qualifier ou contrôler un modèle **DOIT**
recalculer la racine des octets qu'elle charge et ne les accepter que si cette racine est égale au
`model_hash` enregistré, selon l'un ou l'autre schéma ; tout autre résultat **DOIT** conduire au refus du modèle. Un chargeur qui lit
les fichiers en flux en les confrontant à une table publiée **DOIT** s'arrêter au premier fichier dont le SHA-256 ou la taille diffère de son
entrée.

- **R3.2c — Sauvegarde DA.** La copie DA `Leased` d'un modèle `content-v1` **DOIT** comprendre l'image empaquetée,
désignée par `ModelWeightsRef`, et un blob de table de fichiers (annexe F.1)
qui désigne l'engagement DA de l'image ; le miroir DA du modèle **DOIT** désigner la table. L'approbation **DOIT**
exiger que le blob de la table soit `Leased`, que son bail ne se termine pas avant celui de l'image, et que son contenu
ait pour empreinte `model_hash` et désigne l'engagement `ModelWeightsRef`. L'éditeur **DOIT** lier
`ModelWeightsRef` tant que le modèle est `Pending` ; dès qu'il quitte `Pending`, la chaîne **DOIT** rejeter toute
liaison autre qu'un rejeu de la référence liée. Un chargeur **DOIT** refuser une table dont la racine
`content-v1` diffère de `model_hash` avant de récupérer l'image, et **DOIT** recalculer l'empreinte de chaque fichier qu'il
découpe dans l'image.

- **R3.2d — Mesure TEE.** Lorsqu'une session TEE revendique un modèle, la CVM du mineur **DOIT** étendre la
racine enregistrée dans RTMR3 sous la forme d'une entrée du journal d'événements TDX, de sorte qu'elle apparaisse dans le rapport d'attestation (*quote*) signé et se retrouve dans
`report_data` ; aucun autre registre ni chemin de mesure n'est accepté. La chaîne **DOIT** n'accepter une preuve
TEE que si la racine mesurée du rapport d'attestation ∈ registre (`Vk::V3` à échec fermé ; le vérificateur dstack analyse
le journal d'événements TDX, le rejoue jusqu'au RTMR3 du rapport d'attestation, et exige que la racine du registre figure parmi les événements
RTMR3). La CVM **DOIT** servir à partir d'une image empaquetée en lecture seule (EROFS) montée sous dm-verity, de sorte que le
noyau vérifie chaque bloc à la lecture. Sous `verity-v1`, la racine de cette image est la racine enregistrée. Sous
`content-v1`, la CVM **DOIT** d'abord contrôler chaque fichier par rapport à la racine de contenu enregistrée, puis l'empaqueter
et la monter localement ; elle **PEUT** étendre la racine dm-verity locale sous la forme d'un événement RTMR3 supplémentaire.

<small>Morceau 025 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**Liaison de la sortie.** `report_data` **DOIT** aussi engager `output_hash` ; le validateur **DOIT** rejeter toute
discordance. **Liaison de la politique de décodage.** `report_data` **DOIT** engager `decode_policy_hash` — un condensé
canonique calculé sur `greedy`/température/top-p/top-k/graine et l'identifiant de transformation. La gouvernance **PEUT** épingler un modèle à
un ensemble autorisé de politiques de décodage dans le registre (≤ `max_decode_policies_per_model`) ;
en l'absence d'épingle, le déploiement de politiques n'est pas bloqué. La préimage de liaison complète figure à
l'annexe F.

#### 3.4 Niveau 2 — Engagements d'activation TOPLOC (plancher obligatoire)

TOPLOC engage les 128 plus grandes valeurs, avec leurs indices, du dernier état caché de chaque token, encodées sous forme polynomiale en
~258 octets / 32 tokens. Un vérificateur réexécute un seul préremplissage et compare les intersections d'exposants, puis
l'erreur de mantisse, à une bande calibrée par la gouvernance pour chaque `(model, precision)`. Les voies engagées et
l'étape réexécutée sont le préremplissage ; un engagement et un contrôle qui couvrent les étapes de décodage et les lient aux
identifiants des tokens facturés (`h_ids`) sont un point ouvert en E.43.

- **R3.4a.** Un engagement TOPLOC **DOIT** être présent pour chaque session (R3.1) et publié sur la DA pour
alimenter le niveau 3. Une borne de détection cryptographique exige en outre que l'engagement lie le
vecteur d'activation contesté, que l'aléa de la contestation soit fixé après l'engagement et que les ouvertures soient vérifiées
par rapport à cet engagement ; le pont de protocole de bout en bout est E.43.

- **R3.4b.** L'arbitrage par bande **DOIT** être à échec fermé (*fail-closed*) pour chaque cellule `(model, precision, backend, GPU)` : tant que
la porte d'activation sur matériel hétérogène d'une cellule n'est pas franchie, l'engagement y est requis mais l'arbitrage y est inerte
(aucune acceptation silencieuse). La politique à deux seuils est accepter / escalader / confisquer ; un verdict intermédiaire *escalader*
**DOIT** être dirigé vers le cycle de vie de l'escalade dans le délai de
`channel_toploc_escalation_window_blocks`, jamais vers
une acceptation silencieuse.

- **R3.4c.** Une substitution non autorisée de modèle, de précision, de prompt, de décodage ou numérique **DOIT** être traitée comme
une fraude d'exécution pouvant faire l'objet d'un litige. La détection que revendique TOPLOC se limite aux cellules validées et aux hypothèses d'engagement,
de contestation et d'arbitrage de E.43. La **qualité** des réponses est **hors du champ du protocole** — elle relève d'un
recours par le marché ou la réputation, jamais d'un verdict de fraude du protocole. Cette frontière est normative.

La formule de la bande de tolérance combine un modèle de divergence honnête et un modèle de projection à contestation secrète ;
les constantes engagées par cellule (`kappa_profile_hash`, `band_tau_accept`, `band_tau_slash`, …) figurent à
l'annexe A. Ces formules donnent des bornes mathématiques conditionnelles, sous les distributions qu'elles énoncent. Elles
n'établissent pas une détection empirique pour chaque cellule modèle/backend/GPU et ne prouvent pas que la chaîne déployée d'engagement,
de contestation, d'ouverture, d'audit et d'arbitrage fait respecter ces hypothèses. Avec un TEE compromis, le
combinateur AND abstrait conserve la borne de secours fournie ; la borne ne vaut que ce que valent le mécanisme de secours
et le pont opérationnel établis indépendamment en E.43.

<small>Morceau 026 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 3.5 Niveau 3 — Réexécution optimiste indépendante et confiscation

La sécurité face à une voie rapide compromise est conditionnée à une réexécution effective dans un **domaine de
confiance différent**. Un jeu de preuve par échantillonnage (*Proof-of-Sampling*) vise une fraction aléatoire : les résultats sont publiés sous caution et un
autre mineur réexécute le travail échantillonné. Pour un mineur neutre au risque, sous une surveillance fixe et des pénalités crédibles
et recouvrables, une inégalité de dissuasion nécessaire est

```
p_effective · collectible_penalty > total_profitable_exposure
```

- **R3.5a.** Il **DOIT** exister ≥1 contestataire habilité (*standing challenger*) honnête — l'agent de la session (pour son propre
canal) ou un validateur actif (pour tout canal), selon le §12.1.

- **R3.5b.** La garantie confiscable **DOIT** couvrir l'exposition simultanée agrégée, et pas seulement une tâche isolée ;
les tâches de grande valeur **DEVRAIENT** escalader vers une preuve ponctuelle ZK (§3.6). Le modèle de réservation et de gains est
un point non résolu en E.45.

- **R3.5c.** Les litiges **DOIVENT** se résoudre sur des données disponibles hors de l'hôte du mineur. Une DA hébergée par les validateurs
supprime la garde par le seul mineur, mais n'est pas indépendante d'une coalition de validateurs (§5.3). La
bissection du litige PEUT recourir à des contrôles ponctuels de Freivalds en `O(n²)`, de sorte qu'une seule couche/GEMM soit réexécutée à la
feuille.

<small>Morceau 027 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R3.5d — Voie de réexécution.** La réexécution des tours échantillonnés ou contestés **DOIT** être effectuée par des
**contrôleurs** cautionnés, dans un domaine de confiance différent de celui du mineur, jamais par des validateurs. Le plancher est de
trois contrôleurs par tour — des opérateurs distincts du mineur et distincts entre eux, assignés par VRF —
qui rendent un verdict **unanime** ; tout désaccord, ou toute indisponibilité des preuves, du modèle ou de la capacité,
**DOIT** être escaladé (§12.1) et **NE DOIT PAS** devenir une acceptation implicite. Un verdict de contrôleur portant une attestation
TEE de la réexécution est un renforcement FACULTATIF qui relève le niveau d'assurance du verdict
et son plafond de valeur autorisé ; il **NE DOIT PAS** abaisser le plancher. Avant de cosigner un quorum de discordance ou de conformité
au seuil du §3.6, un validateur **DOIT** vérifier l'assignation, les cautions des contrôleurs, la liaison des signatures
à l'engagement et au tour, ainsi que l'unanimité. L'identité d'un contrôleur **DOIT** être une identité de mineur calibrée
au sens du §2.4 — mise en jeu propre proportionnelle à la capacité, plafond de calibration accepté et empreinte matérielle
attestée de façon indépendante — à laquelle s'ajoute la caution de contrôleur ; un simple compte cautionné n'est pas éligible comme contrôleur.
L'assignation **DOIT** être un échantillonnage par VRF, pondéré par la mise en jeu, sur ce pool, à l'exclusion du compte
et de l'empreinte du mineur de la session, et les trois contrôleurs assignés **DOIVENT** porter des empreintes distinctes deux à deux, de sorte qu'un
adversaire détenant la part `q` du poids de sélection du pool s'empare des trois sièges avec une probabilité
d'au plus `q³`, bornée par le coût Sybil du §2.4. Une acceptation unanime n'est pas définitive : pendant la fenêtre de
contestation de R12.1f, tout contestataire habilité (*standing challenger*) PEUT l'escalader, en tirant une nouvelle assignation disjointe de la
première, et un contrôleur dont le verdict est infirmé **DOIT** perdre sa caution. Les champs du verdict et la rémunération
des contrôleurs relèvent de E.53.

Ici, `p_effective` est la chaîne de probabilités
`P(selected) · P(data | selected) · P(challenge | selected,data) · P(included | selected,data,challenge) · P(upheld | selected,data,challenge,included) · P(collectible | selected,data,challenge,included,upheld)`. Chaque facteur est conditionné par tous les événements
qui précèdent ; c'est la règle de la chaîne, et non une hypothèse d'indépendance ou de Markov. L'inégalité ne suffit pas, à elle seule, à établir un équilibre de Nash pour
les contestataires, les coalitions, la corruption ou les acteurs byzantins. La confiscation relève de `pallet_miner_slashing` ; le jeu
de litige de session est décrit au §12.1.

<small>Morceau 028 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 3.6 Niveau 4 — Règlement sur la chaîne, agrégation ZK et quorum BFT de validateurs

Le **rail direct par preuve** règle le travail synthétique ou fantôme, de calibration et de simulateur ; **les sessions payées
des agents se règlent par le canal de calcul** (§12.1), où le quorum de validateurs agit comme instance de résolution
des litiges plutôt que comme gardien de chaque crédit. Sur le rail direct :

- **R3.6a.** Un mineur soumet une preuve via `submit_stark_batch(...)`, enregistrée dans `PendingVerifications`
avec une protection contre le rejeu (`ProcessedTasks[task_hash]`).

- **R3.6b.** Le crédit **DOIT** exiger un quorum BFT de validateurs. Les validateurs exécutent hors chaîne la vérification
du rapport d'attestation (*quote*) TEE DCAP/dstack et soumettent des lots signés de `ValidatorAttestation` via
`submit_validator_attestations`. La chaîne **DOIT** : vérifier chaque signature sr25519 ; contrôler que chaque signataire
est un validateur actif (`pallet_validators::ActiveValidators`) ; imposer l'accord sur
`(task_hash, gn_weight, latency_ms, model_hash, output_hash, decode_policy_hash, tee_type, quote_verified, event_log_verified, hardware_id_hash)` dans tout le lot ; exiger les deux booléens
de vérification ; et exiger
`ceil(active_count × validator_attestation_threshold).max(1)` validateurs distincts (seuil par défaut
`validator_attestation_threshold` = 2/3, modifiable par la gouvernance root).

- **R3.6c.** Une fois le quorum atteint, la chaîne **DOIT** vérifier la liaison de `report_data` et la concordance de l'`output_hash`, créditer
`gn_weight` et déclencher `OnProofVerified`.

Il n'existe **aucun** registre d'oracles distinct ; l'autorité d'attestation est un quorum BFT de validateurs actifs
qui sécurisent déjà le consensus. Le **pallet Aggregate** rassemble les empreintes des énoncés vérifiés (`keccak256`)
en racines de Merkle par domaine, pour l'envoi vers d'autres chaînes ; les vérificateurs de règlement (Groth16-161 …
EZKL-169, TEE-170) relèvent de
**l'agrégation zkVerify — ils ne prouvent pas l'inférence.** Des preuves ponctuelles ZK facultatives couvrent les tâches de plus grande valeur.

<small>Morceau 029 — le mineur payé pour le premier jet a rendu ce passage en anglais ; il a été traduit à la main.</small>

#### Justification et sources (non normatif)

La pile s'appuie sur des mécanismes et des prototypes publiés (inférence confidentielle en TEE — Azure CVMs, Phala, Tinfoil ;
mesure du modèle par dm-verity — Tinfoil Modelpack ; engagements d'activation TOPLOC — Prime Intellect,
arXiv:2501.16007 ; voie rapide TEE + réexécution par échantillonnage + confiscation — VeriLLM, coût de ~1 %, arXiv:2509.24257,
SPEX arXiv:2503.18899, EigenAI arXiv:2602.00182 dont l'inférence *déterministe* supprime la bande de bruit
en virgule flottante, Optimistic TEE-Rollups arXiv:2512.20176 ; liaison des poids à l'attestation — Laminator
arXiv:2406.17548, Attestable Audits arXiv:2506.23706). La reformulation qui rend le TEE facultatif s'appuie sur
`sessionVerifier_survives_broken_tee`, vérifié par machine (le combinateur ET abstrait conserve la borne de secours
qui lui est fournie face à un rapport d'attestation falsifié), et sur la conception du niveau SOFT (E.33). Les schémas d'engagement
qui prennent la suite (TensorCommitments arXiv:2602.12630, DiFR
arXiv:2511.20621, suivi des log-probabilités arXiv:2512.03816) s'y insèrent comme des points (ε, φ) mesurés — leur gain
porte sur le *coût* de la vérification, pas sur la garantie.

Présentations pas à pas : ELI5 ·
Feynman ·
session-lifecycle-runbook.md. Documentation par niveaux :
verification-architecture.md, verification.md,
verification-economics-bounds.md,
dispute-reexecution-tradeoffs.md,
formal-to-implementation-bridge.md. Dérivation de la bande :
toploc-band-derivation.md ; R1–R4 opérationnels :
toploc-r1-r4-research.md ; écart de conformité côté décodage par rapport à
R3.4c : decode-substitution-gap.md. Granularité de l'audit des
générations longues : turn-audit-granularity.md. Primitives du niveau 3 :
freivalds-bisection-spec.md,
commodity-reexecution-reference.md (tinygrad + Colibri comme candidats pour réexécuter les feuilles sans GPU obligatoire),
distribution-audit-tier-design.md,
cheap-miner-hardware-profiles.md,
claim-then-audit-image-commitments.md. Mesure du travail
GPU + voie de certificats premium : gpu-work-measurement-verification-study.md,
batch-work-certificates-spike.md,
gemm-certificate-format-spec.md,
kv-commitment-carryover-design.md,
zk-prover-overhead-audit-lane.md,
zk-audit-settlement-design.md (verdicts d'audit enveloppés en ZK + comptabilité du règlement, étude exploratoire de conception) ; gouvernance de la pile
verification-scheme-registry.md. Surface de confiance :
`docs/trust-surface.md`. Éléments de relecture et classification des hypothèses :
prepublication-evidence.md. Gains d'audit conditionnels, garantie
partagée et éléments sur la voie de recouvrement : audit-economics-evidence.md.
Provenance : `D-0404` (`model_hash`
mesuré), `D-0535` (identité `content-v1` tirée des SHA-256 publiés par fichier), `D-0406`/`D-0414`
(autorité d'attestation), `D-0431` (TOPLOC obligatoire), `D-0501`
(portée des affirmations et garanties conditionnelles). Formel :
`FlopSpecs/Crypto.lean`,
`FlopSpecs/TeeAttestationFlow.lean`,
`FlopSpecs/Verification.lean`,
`FlopSpecs/VerificationComparison.lean`,
`reference_proof_verification.qnt`. Statut :
annexe H.

<small>Morceau 030 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### 4. Comptage en FLOP effectifs

#### 4.1 Exigences

- **R4.1 — Unité.** Le travail **DOIT** être comptabilisé en unités versionnées de travail de référence `F_eff`, avec
`G_n = floor(F_eff / 10⁹)`. Il s'agit d'une convention comptable déterministe du protocole ; elle est distincte
des décomptes physiques d'instructions FP16/INT8/INT4, de l'énergie, de la latence et des poids de certificat.

- **R4.2 — Comptabilisation du travail de référence.** `G_n` **DOIT** être calculé à partir des entrées de l'exécution par la
primitive déterministe partagée `no_std` (`hp_poui::flop_meter`, reproduite à l'identique dans
`tee-bridge/inference/attestor/flop_meter.py`), et non dérivé du simple `2·P·N`. Les entrées comprennent les
longueurs du prompt et du contexte, le nombre de tokens générés, les termes de paramètres actifs/MoE et le terme d'attention
définis par la formule de référence. Exécuter le compteur dans un TEE n'en fait pas un compteur physique
d'instructions et n'établit pas un travail non modélisé de routage, de cache, de traitement par lots ou de décodage spéculatif.

- **R4.3 — Le garde-fou ne fait que rejeter.** Un garde-fou de vraisemblance **DOIT** rejeter (sans jamais l'écrêter ni la réécrire) une demande
dont le débit implicite `gn·1000/latency_ms` dépasse
`throughput_tripwire_gflops_per_sec` (à échec fermé,
commutable par la gouvernance, actif par défaut). Le plafond MLPerf par GPU et le plancher de sous-déclaration s'activent là où
l'identifiant de GPU attesté et les nombres de tokens attestés sont liés (`g_n` de la feuille de transcription).

- **R4.4 — Représentation.** Le `G_n` réglé est un nombre non signé d'unités entières d'un milliard de FLOP de référence.
Les demandes du rail direct utilisent `u64` ; les feuilles de session, les reçus, les agrégats et les soldes utilisent `u128`. Les deux utilisent
des entiers petit-boutistes de largeur fixe dans les préimages signées ou hachées, et l'encodage à largeur fixe de SCALE dans les appels
et le stockage. Les implémentations **DOIVENT** arrondir à l'entier inférieur une seule fois, à `F_eff / 10⁹`, rejeter une valeur qui sort de la largeur
de destination et utiliser une agrégation vérifiée ; elles **NE DOIVENT PAS** arrondir, écrêter, réinterpréter des valeurs historiques, ni attacher
à ce champ une sémantique physique d'opérations FP16/INT8/INT4, de joules, de latence ou de poids de certificat. Ces mesures
relèvent d'une télémétrie typée séparément.

- **R4.5 — Comptabilisation du cache.** Le profil de transmission v1 facture en entier le terme de prompt et de contexte de la formule de référence,
y compris un préfixe de cache KV réutilisé. La réutilisation du cache peut réduire la latence ou le travail physique, mais elle ne minore pas
le `G_n` réglé. Une remise de cache liée à une preuve exige une nouvelle version du compteur ou du profil ; elle **NE DOIT PAS** modifier silencieusement
les montants des feuilles ou des reçus existants (E.22 ; #1153).

<small>Morceau 031 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 4.2 Le modèle de décompte des opérations

Le décompte du travail de référence prend en compte les paramètres actifs (en tenant compte du MoE), le terme quadratique d'attention et le plongement ;
il est calé par KAT sur le décompte analytique de modèles de référence (Llama-3-8B → 16, Llama-3-70B → 140
`G_n`/token ; parité Rust ⇄ Python). Les recoupements (compteurs de performance du GPU par CUPTI/DCGM ; énergie par
`nvml`) sont lus dans l'enclave comme des bornes physiques.

L'heuristique simple n'est qu'un **contrôle de vraisemblance** (R4.3), jamais un montant facturé :

```
F_eff ≈ 2 · P_active · N + 2 · n_layer · n_ctx · d_attn (attention term)
```

Par token et par couche : QKV `6d²`, sortie d'attention `2d²`, FFN `16d²`. Le simple `2·P·N` est exact à un facteur ~2–3× près (il
omet le terme quadratique d'attention, le plongement d'entrée et de sortie, LayerNorm/softmax ; le MoE utilise les paramètres *actifs* ;
le cache KV a un effet sur la bande passante, pas sur les FLOP). Exemples de référence (≈, sous les hypothèses d'architecture
indiquées) : Llama-3-8B 16, DeepSeek-V3 74 et Llama-3-70B 140 `G_n`/token. Les chiffres des modèles propriétaires
ne sont pas des mesures du protocole.

**Tarification et travail.** Les prix sont annoncés en tokens, avec des multiplicateurs de contexte et de modèle, alors que le travail est compté
en `F_eff` (frais de `flop-poui` : `(base+priority)·gflops/1000·precision_mult`). La répartition des frais de transaction
entre destinataires est spécifiée au §9 et à l'annexe D. `G_n` ne permet pas à lui seul de convertir un devis externe par token
en un prix de session comparable ; le contrat versionné de devis avant session, l'interface qui l'héberge et les
points qui le bloquent encore font l'objet de E.55.

<small>Morceau 032 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### Justification et sources (non normatif)

Le `G_n` en travail de référence, assorti d'un garde-fou qui ne fait que rejeter (sans jamais réécrire le montant facturé), relève de `D-0405` ;
`D-0501` précise que le compteur est une règle comptable et non une mesure physique exacte. Fondements :
latency-gflop-calibration.md,
workload-class-metering.md,
gpu-precision-tripwire-note.md. Formalisation :
`FlopSpecs/Calibration.lean`,
`FlopSpecs/Computable.lean`. Éléments de revue :
prepublication-evidence.md. Points ouverts : E.34 (classes de charge de travail
hors LLM) et E.22 (remise de cache liée à la preuve). État :
annexe H.

### 5. Architecture en chaîne / hors chaîne et dimensionnement

#### 5.1 La séparation

| En chaîne (minimal, critique pour le consensus) | Hors chaîne (lourd, non fiable mais vérifié) |
| --- | --- |
| Vérification des attestations des validateurs (signatures sr25519 + quorum BFT + report_data) ; rejeu ; crédit des G_n | Exécution de l'inférence ; production du rapport d'attestation (*quote*) (lorsqu'elle s'appuie sur un TEE) |
| Racines de Merkle d'agrégation des preuves ; arbitrage des litiges + confiscation | Vérification DCAP (tee-bridge, dstack-verifier) — par les validateurs, hors chaîne |
| Mise en jeu, acquisition progressive, registres, références de calibration, règlement HTLC ; engagements de DA (DataRef) + audits « servir ou être confisqué » (pallet_da_registry) | Engagement TOPLOC + réexécution ; DA souveraine assurée par les validateurs pour les preuves, les rapports d'attestation et les entrées-sorties (§5.3) ; relais inter-chaînes |

**Asymétrie de la vérification (normatif).** La chaîne **NE DOIT PAS** réexécuter le modèle ; elle ne tranche
que les attestations et les litiges. La confiance se reporte sur (a) la racine de confiance (RoT) matérielle *là où elle est revendiquée*, (b) la confiscation économique,
(c) la réexécution indépendante — jamais sur l'exécutant.

#### 5.2 Dimensionnement des blocs et des transactions

Le runtime configure une longueur maximale de bloc de 5 MiB : les appels de classe Normal peuvent consommer au plus 3 932 160 B
(75 %), tandis que les appels de classe Operational peuvent utiliser la totalité des 5 242 880 B. Son plafond de ref-time, indépendant, est de
750 000 000 000 par bloc, dont 562 500 000 000 sont disponibles pour la classe Normal ; la taille de preuve est elle aussi une
dimension du poids. Le travail de base des blocs et des extrinsèques ainsi que le trafic concurrent consomment ces enveloppes.

Ce sont des maxima d'admission, et non un profil de propagation, d'exécution, de débit, de service ou de finalité. D-0502
propose de retirer l'ancien scénario à 125 000 B. Savoir ce qui contraint en premier — les octets, le ref-time, la taille de preuve, l'accès à l'état,
la capacité de service ou les communications de finalité — exige les mesures du runtime et du réseau prévues par E.46.

<small>Morceau 033 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 5.3 L'empreinte d'une tâche vérifiée et la DA souveraine

Une tâche vérifiée **DOIT** n'engager en chaîne que ~32 B par blob, et non les octets eux-mêmes. Le plafond de ~2 MB de `StarkProof`
est un **chemin de données d'appel à la soumission** (la preuve voyage transitoirement dans l'extrinsèque et est élaguée avec le bloc), et non
un stockage permanent — les preuves, les rapports d'attestation et les entrées-sorties vivent dans la DA, référencés par leur empreinte :

```
direct-rail attestation Vec bytes/claim = compact_len(quorum_size) + 275 B × quorum_size
off-chain (DA, by DataRef) = proof_data, TEE quote (5–10 KB), event log (≤256 KB)
```

La taille SCALE actuelle, à champs fixes, est de 275 B par `ValidatorAttestation` ; le sous-ensemble signé fait 179 B.
Le lot de signatures croît linéairement avec la taille du quorum. Les jeux d'essai SCALE, vérifiés contre le code source, comprennent les
indices de pallet et d'appel du runtime, le préambule nu v5, la longueur compacte externe et les signatures de validateurs incorporées. Avec
la règle par défaut des deux tiers, 100 validateurs actifs exigent 67 signatures : le vecteur d'arguments fait
18 427 B et l'extrinsèque complet 18 434 B. Au maximum pris en charge pour l'ensemble actif, soit 200, 134
signatures donnent respectivement 36 852 B et 36 859 B. La différence de sept octets se compose de deux octets d'indice
d'appel, d'un octet de préambule nu et d'un préfixe de longueur de quatre octets. Le comité de finalité est un ensemble distinct,
plafonné à 100 ; 1 000 validateurs actifs n'est pas un état du runtime pris en charge. Aucune agrégation de signatures
de taille constante n'est spécifiée. Ces mesures en octets ne sont pas converties par division en une affirmation de débit ; les poids
facturés, le trafic concurrent et la finalité restent des contraintes distinctes. Jeux d'essai complets et limites :
prepublication evidence.

**Exigences de DA (souveraine, hébergée par les validateurs, libellée en FLOP).**

- **R5.3a.** Le stockage de la DA **DOIT** ne dépendre d'aucune monnaie, d'aucun jeton ni d'aucun réseau externe ; **les validateurs sont les
nœuds de stockage**, sous mise en jeu. `pallet_da_registry` ne conserve qu'un
`DataRef = (commitment, provider_id, retention_class)`, ainsi que le sous-ensemble de validateurs assigné et la comptabilité
des audits ; les octets codés par effacement (Reed–Solomon de rendement ½, `da_shard_count`
R=6, `da_min_replication_factor` k=3 fragments quelconques suffisant à reconstruire) vivent
hors chaîne sur un sous-ensemble déterministe tiré uniformément parmi les sièges actifs (`hash(commitment) → subset` ;
sièges égaux, D-0539). Comme
l'éditeur peut influencer un engagement, la règle anti-*grinding* de l'assignation, la diversité des opérateurs et des domaines de
défaillance, le processus de réparation et le budget cumulé de rétention restent ouverts dans
E.47.

- **R5.3b — Servir ou être confisqué.** Les audits de récupérabilité (selon le schéma à réponse connue de la tâche fantôme, *Ghost Task*) **DOIVENT** confisquer
une part bornée (`da_serve_or_slash_percent`, classe des fautes de disponibilité, et non
fraude) de la caution d'un validateur qui ne sert pas. Une pénalité **DOIT** être recalculée à partir de l'ensemble de validateurs *en vigueur*
(sans jamais confisquer, sur une base périmée, un fournisseur sorti par rotation).

<small>Morceau 034 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R5.3c — Tâche de DA du protocole.** La DA des preuves du protocole et celle des modèles sous bail, au titre de cette section, sont des
**tâches** des validateurs, financées par la part des validateurs dans les récompenses de bloc et les frais ; ces tâches **NE DOIVENT PAS** facturer
de frais de stockage ou de récupération à l'octet. Le mécanisme « servir ou être confisqué » fait respecter la tâche financée. Les objets applicatifs payants
**DOIVENT** utiliser le contrat distinct du §5.4.

- **R5.3d — Classes de rétention.** `Ephemeral` (≥ fenêtre de contestation, puis élagable) couvre
les rapports d'attestation, les preuves, les transcriptions et les entrées-sorties — **sans frais**, le spam étant borné parce que ces blobs ne peuvent être créés que
par des flux soumis à des frais. `Leased` couvre les poids des modèles (les images empaquetées et leurs tables de fichiers, R3.2c) — une durée fixe, **sans
frais de stockage** mais avec un **dépôt anti-spam remboursable** (`bytes ×``da_lease_deposit_per_byte`,
retenu sous un motif de retenue dédié, **restitué en totalité** à l'élagage ou au retrait — jamais un revenu),
prolongeable gratuitement par n'importe qui (`top_up_lease`, frais de transaction seulement), élagué seulement après `lease_end + grace`
(14 j). Pour les deux classes de rétention, l'élagage **DOIT** rejeter un blob tant qu'un consommateur détient une
**épingle** d'utilisation (`pin_count > 0`) ; une épingle **NE DOIT PAS** repousser l'échéance de rétention ni permettre une nouvelle
utilisation après l'expiration. L'élagage **DOIT** être récupérable : l'empaquetage et la
racine mesurée sont déterministes, si bien qu'un nouveau téléversement reproduit les mêmes engagements et que l'identité
(`MeasuredRoots`) survit.

- **R5.3f — Retrait d'un bail.** L'éditeur, et aucun autre compte, **PEUT** appeler
`withdraw_lease(commitment)` pour un blob `Leased`. L'appel **DOIT** rejeter un blob inconnu ou qui n'est pas sous bail,
un signataire autre que l'éditeur, ou tout blob dont `pin_count > 0` ; l'éligibilité **NE DOIT PAS**
dépendre de `lease_end`. Aux fins du retrait, un `top_up_lease` fait par un tiers **DOIT** seulement repousser
l'horizon d'élagage : il **NE DOIT PAS** lier l'éditeur à cet horizon ni donner à celui qui a prolongé le bail droit à un
remboursement. Un retrait réussi **DOIT** supprimer le blob, de sorte qu'aucun nouvel audit ne puisse être émis contre
lui, et rembourser la totalité du dépôt à l'éditeur. Le retrait ne résout pas à lui seul un audit
déjà émis contre le blob ; la manière dont un tel audit se résout reste ouverte (E.47).

- **R5.3e — Service à l'épreuve des réorganisations.** L'indexeur hors chaîne **DOIT** ne servir que les hauteurs situées dans le préfixe
finalisé d'AlephBFT (un bloc finalisé ne peut jamais devenir orphelin), jamais la meilleure tête de chaîne.

<small>Morceau 035 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R5.3g — Allocation des preuves de session.** Seul le mineur désigné d'un canal financé à l'état Open
**PEUT** allouer des preuves Ephemeral par l'intermédiaire du pallet de session composant. L'allocation **DOIT**
être bornée à un emplacement d'activation immuable par tour du SLA et à une seule transcription finale. Les octets
d'activation **NE DOIVENT PAS** dépasser le plafond d'activation de session ;
les octets de la transcription canonique FCC4 **NE DOIVENT PAS** dépasser 40 + 351 × max_turns du SLA. Une nouvelle tentative identique
**DOIT** vérifier l'éditeur d'origine, la taille, la classe de rétention et la liaison de registre non expirée,
sans renouveler l'expiration ; une liaison d'emplacement occupé contradictoire, expirée ou manquante **DOIT** entraîner un rejet.
L'enregistrement **NE DOIT PAS** suffire à remplir les conditions TOPLOC, de preuve ou de paiement. Les éditeurs **DOIVENT** établir
un enregistrement finalisé avant le téléversement vers les fournisseurs assignés, et vérifier la garde et la reconstruction.
Après la génération de la preuve, la mise hors service **DOIT** revérifier les octets exacts des preuves, la garde actuelle et
la rétention naturelle sur tout l'horizon de litige, avant le règlement. La fermeture terminale du canal
**DOIT** supprimer la comptabilité des allocations sans modifier le contrat de rétention de la DA.

Le bail remplace un niveau « persistant » non borné — un modèle reste pertinent 6–12 mois. Sortir le rapport d'attestation (*quote*) TEE
du serveur HTTP du mineur supprime la garde par le seul mineur. Cela ne rend pas la disponibilité indépendante de
l'ensemble des validateurs : l'enregistrement, une entrée non expirée, des audits ponctuels réussis et la possibilité de reconstruction sur
tout le cycle de vie du litige sont des prédicats distincts. « Servir ou être confisqué » est une incitation conditionnée aux audits et à la
réparation, non une garantie inconditionnelle de disponibilité (E.47).

<small>Morceau 036 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### Justification et sources (non normatif)

Cible de dimensionnement et décision d'une DA souveraine : `D-0402` (DA souveraine assurée par les validateurs), `D-0412` (la DA est une
tâche des validateurs, sans frais à l'octet ; remplace les dispositions de D-0402/D-0407 relatives aux frais), `D-0407` (stockage des modèles sous bail).
`D-0521` étend aux blobs Ephemeral la protection de l'élagage par épingle, sans repousser leur expiration.
R5.3f combine la règle de D-0407, selon laquelle les baux en cours d'utilisation restent stockés, avec le retrait par l'éditeur et
la règle du dépôt intégralement remboursable de D-0412.
Conception complète : da-sovereign-validator-design.md ; dimensionnement :
indexer-scaling.md, scaling-500k-agents.md,
scaling-500m-1b-agents.md,
r3-throughput-ceiling.md. Formel :
`FlopSpecs/DataAvailability.lean`,
`FlopSpecs/DaProviderRotation.lean`,
`FlopSpecs/IndexerReorgSafety.lean`,
`reference_da_retrievability.qnt`. Arithmétique de revue et hypothèses de
disponibilité : prepublication-evidence.md. Clarification de la provenance :
`D-0501`. État :
annexe H.

#### 5.4 Mémoire des agents et stockage payant de données

**Exigences**

- **R5.4a — Périmètre et empreinte sur la chaîne.** Les agents **PEUVENT** stocker des octets applicatifs arbitraires, notamment
des mémoires, des documents, des jeux de données et des index chiffrés, dans un espace de noms `PaidObject` distinct, hébergé
par des validateurs cautionnés. FLOP n'est pas une chaîne de stockage : la chaîne **DOIT** ne détenir que l'état du tarif et de la
capacité par époque, une `CapacityReservation` par payeur, les points de contrôle d'époque par fournisseur, les voies de service
et la comptabilité ; les engagements d'objets, les manifestes et les têtes de mémoire ordinaires **DOIVENT** résider auprès du
groupe de fournisseurs assigné et n'atteindre la chaîne que par les racines de points de contrôle et les litiges. Les tâches
`Ephemeral` du protocole et `Leased` des modèles **DOIVENT** conserver la tarification du §5.3. Les téléversements applicatifs généraux
**NE DOIVENT PAS** entrer dans ces classes subventionnées par l'API des objets payants. L'admission **DOIT**
authentifier le flux d'origine, de protocole ou de modèle, et faire respecter ses limites de ressources ; une étiquette de classe
ou de type de contenu fournie par l'appelant **NE DOIT PAS** établir l'éligibilité. Une réservation **PEUT** contenir de nombreux
espaces de noms, objets et têtes de mémoire ; les agents, les sessions et les sous-agents **DEVRAIENT** opérer à l'intérieur de la
réservation d'un seul payeur, au moyen d'habilitations déléguées ancrées dans les limites de clé de session du portefeuille d'agent,
de sorte que l'état sur la chaîne croisse avec le nombre de payeurs, et non avec celui des agents, des sessions ou des objets.

<small>Morceau 037 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R5.4b — Confidentialité et autorité.** Les clients **DOIVENT** chiffrer le contenu privé et son manifeste
privé avant le codage par effacement, au moyen d'un chiffrement authentifié, avec une clé d'objet neuve et des nonces
uniques. L'authentification **DOIT** lier la chaîne, l'espace de noms, la version de l'objet et la position du segment. Ces
obligations de chiffrement et de génération de clés **DOIVENT** être appliquées par les clients conformes ; l'admission d'une enveloppe
**NE DOIT PAS** être présentée comme la preuve qu'un téléverseur quelconque a chiffré de manière sûre ou gardé sa clé
secrète. Les validateurs **DOIVENT** contrôler les bornes des champs de l'enveloppe versionnée, ses suites déclarées, ses engagements,
ses signatures et son autorisation ; ils **NE DOIVENT PAS** exiger le texte en clair ni les clés de déchiffrement. Sans
preuve spécifiée séparément, les validateurs **NE DOIVENT PAS** prétendre vérifier les étiquettes AEAD, l'entropie des clés ou
l'absence de texte en clair. Les autorités de lecture, d'écriture, de renouvellement, de suppression et de paiement
**DOIVENT** être délimitées séparément par des habilitations autorisées par le propriétaire et liées au sujet, à l'espace de noms/objet,
à l'opération, à l'expiration, à l'époque de politique et aux limites. Chaque requête **DOIT** prouver la possession de la clé du
sujet autorisé et lier sa méthode, sa ressource, le condensé de son corps et son nonce anti-rejeu. La délégation **NE DOIT PAS**
élargir l'autorité. Les contrôles d'habilitation **DOIVENT** utiliser l'état de politique finalisé et échouer de manière fermée lorsqu'il est périmé.
L'autorisation de paiement **DOIT** aussi respecter les plafonds de dépense agrégés du portefeuille d'agent et de la clé de session.

<small>Morceau 038 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R5.4c — Intégrité, têtes de mémoire et points de contrôle.** Un objet **DOIT** être immuable et engagé
par l'empreinte du texte chiffré, les engagements des fragments encodés, la longueur du texte chiffré et la version du codec/profil. Le
manifeste privé **DOIT** authentifier l'interprétation du texte en clair et la disposition des segments. Chaque
espace de noms **DOIT** avoir un `NamespaceManifest` (objets, versions, marqueurs de suppression et têtes) séquencé
par le groupe de fournisseurs assigné : le fournisseur placé en premier dans l'ordre de la génération d'assignation finalisée
est le séquenceur ; une mise à jour de tête **DOIT** être une comparaison-échange (*compare-and-swap*), autorisée par le propriétaire, par rapport à la
version précédente exacte, et un `HeadReceipt` **DOIT** porter le quorum de tête E.54 de signatures de fournisseurs
couvrant l'espace de noms, la clé, la version précédente, la nouvelle version, l'objet et la séquence, avant qu'un client ne considère
la mise à jour comme engagée. Les mises à jour périmées **DOIVENT** échouer. La mise à jour d'une tête **NE DOIT PAS** supprimer une
version conservée. Deux reçus signés par un même fournisseur pour des successeurs contradictoires de la même version
**DOIVENT** constituer une faute d'équivoque objective. Chaque fournisseur assigné **DOIT** publier un
`ProviderCheckpoint` par époque, qui engage les racines de manifeste et de têtes de chaque espace de noms qu'il
sert ; un client **DOIT** pouvoir obtenir une preuve d'inclusion, et un point de contrôle manquant ou contradictoire
**DOIT** constituer une faute après la fenêtre de grâce E.54. La lecture d'une tête **DOIT** ne nécessiter ni voie ni
frais : c'est une lecture auprès d'un fournisseur, vérifiée par rapport au quorum de reçus et, lorsqu'il est disponible, au dernier
point de contrôle. Un propriétaire **PEUT**, à la place, épingler une tête sur la chaîne avec `set_memory_head` ; une tête finalisée
sur la chaîne **DOIT** faire autorité pour cette clé sur les reçus des fournisseurs. Si le séquenceur manque le délai de
réponse E.54, le fournisseur suivant dans l'ordre de la génération **DOIT** prendre le relais, en reprenant à partir de la
séquence la plus élevée couverte par un reçu de quorum. Les clients **DOIVENT** vérifier les preuves de fragments, l'engagement du texte chiffré
reconstruit, l'authentification du déchiffrement et la version demandée avant d'accepter les données. L'authenticité
du stockage **NE DOIT PAS** être présentée comme la vérité des déclarations stockées.

<small>Morceau 039 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R5.4d — Capacité, assignation et activation.** À chaque époque, un validateur éligible **PEUT** publier une
`CapacityDeclaration` des octets encodés qu'il servira au tarif de cette époque, la garantie E.54
étant réservée ; la déclaration **DOIT** valoir consentement à l'assignation, et la capacité déclarée
comme la garantie **NE DOIVENT PAS** être réutilisées pour des obligations simultanées. L'unité financée **DOIT** être une
`CapacityReservation` qui lie un payeur, un nonce unique, les octets encodés réservés `c_i` par fournisseur,
la durée, la version du tarif, la génération d'assignation, le profil de service et le séquestre. L'assignation **DOIT** être un
échantillon aléatoire du protocole, pondéré par la mise en jeu, parmi les déclarants disposant de capacité libre, tiré de l'aléa
finalisé après l'ouverture, selon le profil d'anti-manipulation de l'aléa (*anti-grinding*) et de domaines de défaillance de E.47 ; le payeur
**NE DOIT PAS** choisir ni influencer ses fournisseurs. Une réservation **DOIT** devenir active, et le loyer
**DOIT** commencer à courir, lorsque l'assignation est finalisée ; pour un payeur dont l'ouverture ne peut pas être placée,
celle-ci **DOIT** aboutir à un échec fermé (*fail-closed*), le séquestre étant restitué. Chaque écriture d'objet **DOIT** viser une réservation active
disposant d'assez d'octets réservés libres pour l'empreinte encodée complète de l'objet, et **DOIT** achever sa
propre activation hors chaîne : un objet est lisible dès qu'un seuil de reconstruction de fournisseurs
assignés a émis des reçus de garde signés pour des fragments validés, et entièrement répliqué dès que tous
les fournisseurs assignés l'ont fait ; un reçu manquant après la fenêtre d'activation E.54 **DOIT** constituer une
faute de ce fournisseur et déclencher une réparation à ses frais. Une garde manquante, un encodage invalide ou un
ensemble de reçus indépendants insuffisant **DOIVENT** faire échouer l'écriture. La seule réception de fragments **NE DOIT PAS**
faire débuter les revenus de mise en place. Les envois en attente **DOIVENT** réserver un débit d'entrée, un travail de validation et une
concurrence bornés avant tout travail coûteux ; une activation abandonnée **NE DOIT PAS** rétablir les budgets
de ressources consommés. Une provision de mise en place remboursable **NE DOIT PAS** être traitée comme le paiement d'un travail d'admission qui a échoué.

<small>Morceaux 040 à 192 : pas encore publiés (à traduire ou en cours de relecture).</small>

---

## Mentions légales

- **Traduction non officielle et inachevée.** Elle n'a été ni relue ni approuvée par FLOP Labs. En cas de divergence, l'original anglais fait foi.
- **Texte d'origine.** FLOP Labs, « FLOP Network Yellow Paper », 0.5.0 (draft), 2026 — © 2026 FLOP Labs, publié sous licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr) dans le dépôt <https://github.com/flop-labs/yellowpaper>.
- **Modifications.** Ce document est une adaptation : le texte est traduit en français, les nombres sont écrits à la française, et le texte est découpé en morceaux numérotés. Le texte traduit est celui de la version en ligne, <https://flop.finance/intro/yellowpaper/>, même version 0.5.0.
- **Traduction.** Proposée sous la même licence, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). Méthode et provenance de chaque morceau : `PROVENANCE.md`.
- **Marques.** La licence ne donne aucun droit sur les marques, les logos et l'identité visuelle de FLOP Labs.
- Dépôt de la traduction : <https://github.com/BgeorgesEth/flop-yellowpaper-fr>.
