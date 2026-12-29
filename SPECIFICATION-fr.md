# Spécification du protocole FLOP — traduction française

> **Traduction non officielle**, ni relue ni approuvée par FLOP Labs. En cas de divergence, **l'original anglais fait foi**. **Traduction relue une fois, sans seconde lecture : 192 morceaux relus sur 192 — 57 011 mots de l'original sur 57 011, soit 100,0 %.** Seuls les morceaux relus figurent ici, dans l'ordre de l'original ; les passages manquants sont signalés. Pour la plupart des morceaux, le premier jet est acheté à un mineur du testnet FLOP, puis contrôlé, relu et corrigé ; les plus courts sont traduits directement. Le détail, morceau par morceau, est dans `PROVENANCE.md`. Les mentions légales sont en fin de document.

<small>Morceau 001 — traduit à la main, sans achat.</small>

Brouillon — la spécification normative du protocole. Les sections marquées « prévu » ne sont pas encore implémentées.

FLOP Network · Yellow Paper

## Spécification normative du protocole FLOP.

<small>Morceau 002 — traduit à la main, sans achat.</small>

Sommaire
- 0. Conformité et guide de lecture
- 0.1 Architecture du système (carte de lecture informative)
- 1. Notation, conventions et glossaire
- 1.1 Glossaire — rôles et logiciels
- 1.2 Horloges du protocole — table canonique
- 1.3 Sigles et termes techniques
- [2. Consensus](#2-consensus)
- 2.1 Exigences
- 2.2 Paramètres cibles
- 2.3 Sûreté — les trois sous-preuves
- 2.4 Modèle Sybil — identités de mineur et de contrôleur
- Justification et sources (non normatif)
- 3. Preuve d'inférence — Architecture de vérification
- 3.1 Exigences
- 3.2 La pile de vérification
- 3.3 Niveau 1 — Attestation TEE et mesure de model_hash (facultatif / niveau HARD)
- 3.4 Niveau 2 — Engagements d'activation TOPLOC (plancher obligatoire)
- 3.5 Niveau 3 — Réexécution optimiste indépendante et confiscation
- 3.6 Niveau 4 — Règlement sur la chaîne, agrégation ZK et quorum BFT de validateurs
- Justification et sources (non normatif)
- 4. Comptage en FLOP effectifs
- 4.1 Exigences
- 4.2 Le modèle de décompte des opérations
- Justification et sources (non normatif)
- 5. Architecture en chaîne / hors chaîne et dimensionnement
- 5.1 La séparation
- 5.2 Dimensionnement des blocs et des transactions
- 5.3 L'empreinte d'une tâche vérifiée et la DA souveraine
- Justification et sources (non normatif)
- 5.4 Mémoire des agents et stockage payant de données
- Justification et sources (non normatif)
- 6. Primitives de la couche de base et autonomie des agents
- [6.1 Primitives](#61-primitives)
- 6.2 Autonomie des agents — fonctionner sans consensus par action
- 6.3 Modèle de transaction et d'état
- 6.4 Pool collaboratif et composition
- 6.5 Primitives cryptographiques et comptes
- Justification et sources (non normatif)
- 7. Calibration matérielle et dérive
- 7.1 Entrée — rafale de banc d'essai
- 7.2 Plafond renouvelable
- 7.3 Dérive et recalibration
- Justification et sources (non normatif)
- 8. Acquisition progressive conditionnée à la performance
- 8.1 Moteur de tâches synthétiques (tâches fantômes)
- 8.2 Conversion de l'ère T et acquisition progressive des airdrops
- Justification et sources (non normatif)
- 9. Émission et offre
- 9.1 Exigences
- 9.2 Gouverneur de survie (désactivé par défaut, armé par la gouvernance)
- 9.3 Configuration de genèse
- Justification et sources (non normatif)
- 10. Échange atomique HTLC
- 10.1 Exigences
- 10.2 Qualification des paires de chaînes
- 10.3 Robustesse des incitations
- Justification et sources (non normatif)
- 11. Invariants de sécurité
- 11.1 Invariants appliqués
- 11.2 Porte de règlement G_n des sessions
- 11.3 Table de confiscation des validateurs
- Justification et sources (non normatif)
- 12. Les agents, acteurs du marché — sessions et règlement
- 12.1 Sessions — flux attesté et règlement agrégé
- 12.2 Réservation de capacité par identité
- 12.3 Classe de menaces des acteurs du marché
- 12.4 Modèle d'adversaire cryptographique
- 12.5 Unité de calcul FLOP (FCU)
- Justification et sources (non normatif)
- 13. Sémantique des défaillances — matrice acteur × défaillance
- 13.0 Politique de règlement en état dégradé (normatif)
- 13.1 Mineur (malveillant ou en panne)
- 13.2 Validateur (consensus + DA + devoirs de leader)
- 13.3 Quorum d'attestation des validateurs (fraction BFT)
- 13.4 Finalité et production de blocs
- 13.5 Agent (rapide, malveillant ou en panne)
- 13.6 Éditeur
- 13.7 Infrastructure hors chaîne
- Justification et sources (non normatif)
- 14. Gouvernance et mises à niveau du protocole
- 14.1 Exigences
- 14.2 Liaison aux FIP
- Justification et sources (non normatif)
- 15. Validateurs — intégration, devoirs, sélection et rotation
- 15.1 Rôles
- 15.2 Intégration (normatif)
- 15.3 Devoirs et intensité en ressources
- 15.4 Sélection — le comité conditionné à la PoI
- 15.5 Resélection et taille de l'ensemble
- 15.6 Le validateur tout au long du cycle de vie d'une session
- 15.7 Confiscation et rétablissement
- Justification et sources (non normatif)
- Annexe A — Référence des paramètres
- Annexe B — Sources
- Annexe C — Cycle de vie du mineur (de bout en bout)
- Annexe D — Carte des frais et des revenus
- Annexe E — Points ouverts de la spécification
- Annexe F — Formats des messages et du stockage
- F.0 Codec et profil de rejet
- F.1 Préimages d'identité et de liaison
- F.2 Attestation et preuve (rail direct, §3.6)
- F.3 Transcription de session (canal de calcul, §12.1)
- F.4 Disponibilité des données (§5.3)
- F.5 Constantes de bande TOPLOC (§3.4)
- F.6 Trace d'acceptation et de règlement
- F.7 Stockage payant d'objets (§5.4)
- F.8 Service FCU et créances SLA
- Annexe G — Index des extrinsèques
- G.1 Canal de calcul — pallet_compute_channel (seule voie d'envoi de l'inférence, §12.1)
- G.2 Rail direct PoI — pallet_flop_poui (synthétique / fantôme / calibration / simulateur, §3.6)
- G.3 Mise en jeu, calibration, acquisition progressive, DA, HTLC
- G.4 Stockage payant d'objets (§5.4)
- G.6 Interface de règlement de la politique de service FCU
- Annexe H — Matrice de conformité et d'état d'implémentation
- H.1 Protocole central
- H.2 Vérification (§3)
- H.3 Comptage, dimensionnement, DA (§4–§5)
- H.4 Primitives, calibration, acquisition progressive, émission (§6–§9)
- H.5 HTLC, invariants, sessions, gouvernance, validateurs (§10–§15)
- Annexe I — Composition du runtime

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
| Rétention DA (éphémère) | 14 jours (da_ephemeral_retention_blocks) | possibilité de récupérer les transcriptions et les rapports d'attestation (*quotes*) | borne R1.2a sur le cycle de vie complet : W > D + (2·⌈log₂ n_max⌉ + 2)·R ; aujourd'hui, 604 800 + 22·7 200 = 763 200 < 1 209 600. Une perte après la durée de vie garantie ⇒ remboursement en mode dégradé, à échec fermé (*fail-closed*), sans verdict par défaut (§13.0) |
| Points de contrôle | quotidiens ; fraîcheur pour les clients légers : 21 jours | ancres de subjectivité faible | les sorties de grande valeur DEVRAIENT attendre le point de contrôle suivant (§15) |
| Sortie de mise en jeu du validateur | 21 jours (validator_unbonding_blocks) | sortie de la mise en jeu du validateur ou du délégant | toute modification de gouvernance qui alourdit les obligations DEVRAIT avoir un délai d'entrée en vigueur ≥ à cette durée (E.9) |
| Durée de vie d'une clé de session | ≤ 864 000 blocs (SessionKeysMaxDuration ; ~10 jours à la cadence cible de 1 s, sans interruption) | autorité déléguée de l'agent | le budget et la limitation à certains pallets bornent l'étendue des dégâts. (Le chiffre de « 60 jours » de certains commentaires du code est une lecture périmée, faite pour des blocs de 6 s ; voir session_key_expiry_days.) |
| Ère de halving | ~730 jours (halving_interval_blocks ; 5 halvings + plancher) | paliers d'émission ; la subvention Labs/Foundation est divisée par deux avec la récompense et prend fin au plancher de l'ère 5 | à chaque halving, des conditions aux limites contre l'exode couvrent le passage de 96 à 48 participants |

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
| Tolérance byzantine | strictement < ⅓ de sièges byzantins au comité (3f < n) |
| Sélection du comité | conditionnée à la PoI et à la disponibilité : mise en jeu + tâche de vérification récemment acceptée + disponibilité de session, par tirage uniforme (hp_consensus::select_committee ; R15.4a–R15.4d) |
| Taille du comité | finality_committee_size = 100 (200 en attente de E.58) |
| Profil de capacité / de latence | aucun ; E.46 reste ouvert |

Le plafond de 100 du comité découle des coûts. Au plancher d'origine de 1,5 FLOP, le pool de récompense des validateurs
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

<small>Morceau 040 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R5.4e — Tarif d'époque.** Tous les paiements de service **DOIVENT** transférer des FLOP existants du payeur vers
les validateurs qui exécutent le service convenu. Les prix **DOIVENT** provenir d'un seul `EpochTariff` par
époque : un taux de loyer rationnel positif ou nul `p/q`, en unités de base par octet encodé réservé et par bloc, avec
`q > 0`, des frais de mise en place uniques `F`, en unités de base par écriture d'objet et par fournisseur, un taux de récupération
`r/s` par octet encodé acquitté, avec `s > 0`, et des frais de demande `f`. Le tarif **DOIT** être
la médiane, pondérée par la mise en jeu, des votes des validateurs qui ont aussi déclaré de la capacité pour cette époque,
écrêtée à la borne de variation par époque E.54 autour du tarif précédent ainsi qu'à tout plancher et
plafond de gouvernance ; un validateur qui ne déclare pas de capacité **NE DOIT PAS** voter. Si la capacité libre
déclarée est restée inférieure à la marge de demande E.54 pendant le nombre d'époques consécutives fixé par E.54, le
tarif **DOIT** augmenter d'un pas égal à la borne, quels que soient les votes ; en l'absence de déclarants, l'époque **DOIT**
n'admettre aucune nouvelle réservation. Le séquestre d'une réservation **DOIT** être égal à `C_rent = Σ_s ceil(c_s × T × p / q)`
au tarif de l'époque d'ouverture, dans la limite du plafond signé du payeur ; chaque écriture **DOIT** être financée à hauteur de `F`
par fournisseur assigné, d'où `C_store = C_rent + Σ_writes n × F`. Le remplissage dû au chiffrement et au codage
d'un objet **DOIT** être compté dans les octets réservés qu'il occupe, et le profil **DOIT** indiquer
l'encodage et le seuil de reconstruction. `F` **PEUT** être nul ; il **DOIT** couvrir tout le travail
ponctuel d'ingestion et d'activation d'une écriture. Les audits planifiés, la réparation, les points de contrôle et la rétention
finale bornée **DOIVENT** être inclus dans le loyer. Le loyer **DOIT** courir sur les octets réservés, qu'ils soient
occupés ou non. Les taux d'une réservation **DOIVENT** rester fixes pendant toute sa durée ; une prolongation **DOIT** utiliser le
tarif de l'époque où elle est financée et **NE DOIT PAS** répéter silencieusement les frais de mise en place. Chaque
prolongation **DOIT** financer une tranche distincte dans la limite de son plafond signé par le payeur. Pour l'emplacement `s` doté de `c_s`
octets réservés, la tranche `k` couvrant les positions de durée `S_k, S_k + L_k)` à `p_k/q_k` **DOIT**
contenir `B_sk = ceil(c_s × L_k × p_k / q_k)` ; les tranches **NE DOIVENT PAS** se chevaucher. Les produits, arrondis
supérieurs, sommes et différences de montants **DOIVENT** utiliser une arithmétique vérifiée et aboutir à un échec fermé (*fail-closed*) en cas de dépassement,
de soupassement ou de dénominateur nul.
Le règlement **NE DOIT PAS** nécessiter d'oracle de prix du jeton. Le vote **NE DOIT PAS** être présenté comme une preuve
de la sincérité des coûts ou d'une capacité suffisante ; la déclaration volontaire de capacité et la règle de variation par pas constituent le
mécanisme d'équilibrage du marché. Le choix du tarif **NE DOIT PAS** assouplir les conditions de placement, de capacité ou de garantie
de R5.4d.

<small>Morceau 041 — traduit à la main, sans achat.</small>

- **R5.4f — Gains et conservation.** Le loyer **DOIT** être libéré du séquestre par la chaîne à chaque
époque, sans réclamation du fournisseur, au profit de chaque fournisseur assigné dont l'état d'audit et de point de contrôle pour cette
époque est accepté selon le profil E.54. Chaque emplacement et chaque tranche de financement **DOIVENT** utiliser un
accumulateur indexé par position `R_sk(τ) = ceil(c_s × (τ − S_k) × p_k / q_k)` pour
`S_k ≤ τ ≤ S_k + L_k`. Un intervalle accepté `[a,b)` à l'intérieur de cette tranche **DOIT** rapporter au
détenteur historique de l'emplacement exactement `R_sk(b) − R_sk(a)` ; un intervalle qui franchit une limite de tranche
**DOIT** y être scindé et utiliser le tarif propre à chaque tranche. Chaque position **DOIT** être créditée
une fois au plus. L'arrondi **NE DOIT PAS** repartir de zéro pour une époque, un segment d'assignation ou une identité de fournisseur ;
l'indice **DOIT** être la position dans la durée contractuelle, jamais le nombre de blocs acceptés.
Un remplacement **DOIT** préserver les accumulateurs de l'emplacement et de la tranche, ainsi que le droit du fournisseur remplacé,
acquis mais non encore libéré, sur ses propres positions, sous réserve de la perte prévue par R5.4j ; il
**NE DOIT PAS** transférer au remplaçant ce droit ni des positions antérieures en échec. Les écarts d'intervalle en échec,
non servis ou perdus **DOIVENT** rester sous séquestre pour être remboursés au payeur à la clôture.
Les intervalles non résolus **NE DOIVENT PAS** libérer de loyer ; la fenêtre de contestation E.54 **DOIT** s'écouler avant
qu'une libération soit définitive, et le loyer couru mais non libéré **DOIT** rester susceptible d'être perdu au titre de R5.4j.
Par emplacement, `paid + held` **NE DOIT PAS** dépasser `Σ_k B_sk`, où `held` est le loyer en suspens réservé
aux intervalles historiques acceptés ou non résolus. La clôture **DOIT** régler les droits subsistants
avant de rembourser `Σ_k B_sk − paid − held` par emplacement ; elle **NE DOIT PAS** rembourser une retenue en cours. Une réparation
**NE DOIT PAS** relever le plafond du payeur. Des frais de mise en place **DOIVENT** être payés
par le bon de la `ServiceLane` du payeur (R5.4g), une fois au plus par écriture, par fournisseur et par objet, et
**NE DOIVENT** devenir acquis qu'après les reçus d'activation de l'écriture et la fenêtre de contestation ; une activation en échec ou
arrivée à expiration **DOIT** les rembourser. Une suppression volontaire après une activation valide **NE DOIT PAS**
rembourser le travail de mise en place acquis. Une réparation ou une passation **NE DOIT PAS** répéter des frais de mise en place. Une réservation **DOIT** être
ferme (*take-or-pay*) : la suppression volontaire d'un objet est un marqueur de suppression dans le manifeste, qui **NE DOIT** ni rembourser, ni régler, ni
modifier le loyer ; elle libère les octets encodés de l'objet pour des écritures ultérieures dans la même réservation et la même
durée. Un payeur **PEUT** transférer à un autre payeur la durée restante et la capacité libre d'une réservation, par
consentement signé selon le profil de transfert E.54 ; un transfert **DOIT** préserver l'ensemble des fournisseurs,
les tarifs, l'historique des assignations et les engagements passés, et **NE DOIT** déclencher aucun remboursement ni répéter
aucuns frais de mise en place. Une résiliation pour faute du fournisseur **NE DOIT PAS** être requalifiée en suppression volontaire ; les montants
contestés **DOIVENT** rester réservés pour l'arbitrage E.54. L'activation en échec et le service non fourni
**DOIVENT** conserver leurs recours distincts. Chaque séquestre de réservation et de voie **DOIT** conserver
`funded = paid_to_validators + refunded_to_payer + remaining_escrow`. Les dépôts de métadonnées remboursables
et la garantie des validateurs **DOIVENT** utiliser des retenues distinctes ; ni les uns ni l'autre ne sont un revenu de service. Les frais de transaction
**DOIVENT** être comptabilisés à part, selon le §9. Les transferts de service **NE DOIVENT PAS** émettre de récompenses ni
compter automatiquement pour les récompenses d'inférence ou pour le crédit de devoir de comité.

<small>Morceau 042 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R5.4g — Voies de service et règlement.** Un payeur **DOIT** financer une `ServiceLane` par fournisseur
assigné avant toute écriture ou tout transfert payants ; la voie paie les frais de mise en place et la récupération, et **DOIT** être
partagée par tous les espaces de noms, sessions et habilitations déléguées relevant de la réservation. L'achat de
stockage **NE DOIT PAS** autoriser des lectures illimitées. La récupération ordinaire **DOIT** être un téléchargement direct
et authentifié, à l'initiative du lecteur, sans retransmission dirigée par l'appelant, ni liste de destinataires, ni diffusion par les validateurs. Une voie **DOIT**
épingler la version du tarif de son époque de financement pour ses compteurs cumulatifs ; un changement de tarif **DOIT**
ne s'appliquer qu'aux voies financées par la suite, les créances de la voie précédente étant préservées. `W_i` **DOIT** compter
les écritures activées, `B_i` **DOIT** additionner les octets acquittés une seule fois par nonce et plage de demande (une nouvelle
demande autorisée portant sur la même plage ajoute de nouveau ses octets), et `N_i` compte les demandes
acquittées. Le montant cumulé **DOIT** être `A_i = W_i × F + ceil(B_i × r / s) + N_i × f`. Les
frais de demande **DOIVENT** être avancés : le bon qui incrémente `N_i` et les frais correspondants **DOIVENT** accompagner
la demande, avant que le fournisseur n'envoie le premier segment de cette demande, et un fournisseur **PEUT** refuser de
servir une demande qui en est dépourvue ; les octets s'accumulent ensuite à mesure que les segments sont acquittés. Les bons
cumulatifs signés par le payeur **DOIVENT** lier la voie, la séquence, l'objet et sa version, l'engagement sur les plages acquittées, les compteurs
et le montant. Seul le fournisseur de la voie, directement ou par un mandataire autorisé agissant en tant que ce
fournisseur, **PEUT** soumettre un encaissement. L'encaissement **DOIT** exiger une séquence strictement supérieure à la dernière
séquence encaissée, chaque compteur cumulatif au moins égal à sa dernière valeur encaissée, un montant égal à
la formule au tarif épinglé, et `already_paid_i < A_i ≤ budget_i`. Il **DOIT** ne verser que
`A_i − already_paid_i` à ce fournisseur fixe, après vérification des signatures, du domaine et de la version, de
l'habilitation et de l'autorisation de dépense, ainsi que du budget de la voie ; une réassignation de fournisseur **NE DOIT PAS** invalider
une créance. Un fournisseur **DOIT** ne servir que contre un bon qui domine le dernier qu'il a accepté,
et **DEVRAIT** encaisser au plus une fois par époque et par voie. La chaîne **DOIT** attribuer les identifiants de voie
à partir de nonces propres à chaque payeur, qui **NE DOIVENT PAS** être réutilisés, y compris après finalisation ou élagage.
Les budgets des voies **NE DOIVENT PAS** dépasser collectivement le séquestre.
Un rejeu, des compteurs périmés, un dépassement, un mauvais bénéficiaire ou un domaine ou une version contradictoires **DOIVENT** aboutir à un échec fermé (*fail-closed*).
Les journaux des validateurs **NE DOIVENT PAS**, à eux seuls, autoriser un débit.

<small>Morceau 043 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R5.4h — Risque de transfert borné.** Le client **DOIT** authentifier un segment avant de l'acquitter ;
le fournisseur **DOIT** plafonner les octets non acquittés et s'arrêter en l'absence d'acquittement de paiement. Les nouvelles tentatives
portant sur une plage déjà acquittée au titre de la même demande **NE DOIVENT PAS** en augmenter la facture ; une nouvelle
demande **DOIT** obtenir une nouvelle autorisation du payeur. Les segments en échec, corrompus ou non acquittés **NE DOIVENT PAS**
être facturés. Chaque demande **DOIT** avoir des bornes sur les octets et le nombre de nouvelles tentatives, l'échéance et la concurrence ;
leur épuisement **DOIT** arrêter le transfert et exiger une nouvelle autorisation payée et une nouvelle admission. La déduplication
de la facturation **NE DOIT PAS** autoriser une remise illimitée des mêmes données. Chaque opération de disque ou de processeur tentée et chaque
octet transmis, y compris l'encapsulation, les nouvelles tentatives et les données non acquittées, **DOIVENT** consommer le budget de ressources
du service correspondant. Avant tout travail, les fournisseurs **DOIVENT** réserver de façon atomique la capacité de demandes, d'E/S, de débit sortant, de concurrence
et de crédit impayé, toutes voies, clés déléguées et connexions confondues, avec des plafonds agrégés par payeur et
à l'échelle du fournisseur. Les remboursements, les nouvelles identités, demandes ou voies et les redémarrages **NE DOIVENT PAS** remettre à zéro
les budgets consommés à l'échelle du fournisseur ; leur reconstitution **DOIT** suivre une politique bornée, fondée sur un temps monotone et
indépendante de la facturation par blocs finalisés. Les budgets délégués **DOIVENT** partager la provision du parent.
Ces bornes **DOIVENT** survivre à un redémarrage ou aboutir à un échec fermé (*fail-closed*). Les plafonds par compte **NE DOIVENT PAS** être présentés
comme résistants aux attaques Sybil, ni les frais des fournisseurs comme une taxe sur le trafic extérieure à la coalition. Le protocole **NE DOIT PAS** prétendre assurer
un échange équitable atomique : les acquittements retenus consomment l'exposition impayée bornée, qui, par
demande, **NE DOIT PAS** dépasser le plafond de segments non acquittés au taux de la voie, diminué des frais de demande
avancés ; les frais avancés constituent l'exposition bornée symétrique du payeur face à un fournisseur qui ne sert pas. Les lectures
en échec **PEUVENT** déclencher une contestation de disponibilité objective et distincte ; l'accusation d'un lecteur, à elle seule,
**NE DOIT PAS** entraîner la confiscation de la mise en jeu d'un validateur.

<small>Morceau 044 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R5.4i — Sécurité du service.** L'entrée de données, les lectures et la réparation payantes **DOIVENT** authentifier l'autorité
compétente (propriétaire, lecteur ou pair assigné) avant tout travail coûteux. L'analyse syntaxique et les négociations de connexion non authentifiées,
ainsi que les vérifications de signature, **DOIVENT** avoir une admission distincte et bornée, en travail comme en mémoire.
Les lectures publiques de preuves, les anciennes routes et les caches **NE DOIVENT PAS** devenir un moyen de contourner les lectures d'objets payantes.
L'autorité de réparation **DOIT** lier une tâche unique, une génération d'assignation finalisée, un objet, une destination
authentifiée, une borne d'octets et de travail et une échéance ; les tâches en double et les nouvelles tentatives **DOIVENT** consommer la même
réserve bornée. Un pair assigné **NE DOIT PAS** obtenir un accès arbitraire aux objets payants. Les ouvertures d'audit
**DOIVENT** être bornées par leur contestation, sans privilège de récupération de plages arbitraires. Les validateurs **DOIVENT** isoler
la capacité et le trafic payants du consensus, des preuves du protocole et des réserves d'audit et de réparation. Les audits
**DOIVENT** lier des contestations imprévisibles, postérieures à l'engagement, aux données de fragments engagées et à l'historique d'assignation ;
publier une réponse attendue puis en accepter l'écho **NE DOIT PAS** établir la garde ni ouvrir droit à des revenus.
L'échantillonnage des audits **DOIT** satisfaire, par fournisseur et par époque, `p_a × c_r ≥ c_s`, où `p_a` est la
probabilité, par époque, qu'un fragment détenu soit contesté, `c_s` est la part de loyer de ce fournisseur pour
l'époque, et `c_r` est le coût d'une nouvelle récupération d'un ensemble de fragments permettant la reconstruction, au taux de
récupération et aux frais de demande du tarif d'époque ; `c_r` **DOIT** être évalué selon la prémisse d'indépendance de E.47 et
**NE DOIT PAS** être pris en compte lorsque les pairs assignés peuvent être de connivence. L'échantillonnage des audits, les défenses
contre le service sélectif, l'arbitrage objectif, les délais de réparation, les plafonds de pertes corrélées et la compensation
finale **DOIVENT**, pour le reste, suivre le profil d'activation de E.54 et E.47.

<small>Morceau 045 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R5.4j — Rotation, révocation et terminaison.** Les obligations payées et la garantie **DOIVENT** rester
imputables au validateur assigné pendant l'intervalle contesté jusqu'à la passation et à l'expiration de la
responsabilité, y compris après une sortie de l'ensemble des validateurs. Les remplaçants **NE DOIVENT PAS** hériter de la faute
d'un autre fournisseur. La valeur susceptible d'être perdue **DOIT** inclure le loyer couru mais non libéré, retenu pendant toute la
fenêtre de contestation ; le profil de caution E.54 **PEUT** déduire ce montant retenu de la garantie explicite
exigée, et le loyer retenu **DOIT** rester susceptible d'être perdu pendant toute la fenêtre de responsabilité.
L'équivoque sur une tête ou un point de contrôle, l'absence d'un point de contrôle après le délai de grâce et l'échec d'un audit
**DOIVENT** être des fautes objectives, traitées selon les dispositions de E.54. La révocation **DOIT** refuser les nouvelles demandes à la
nouvelle époque de politique finalisée, tout en préservant les bons valides selon les règles de fermeture et de créance de la voie
financée. La borne de fermeture d'une voie **DOIT** être le bloc qui inclut la fermeture par le payeur, ou la fin de la
réservation si elle est antérieure, et **NE DOIT PAS** bouger une fois fixée, y compris en cas de fermeture répétée, de révocation ou de rotation
du fournisseur. La fermeture **DOIT** arrêter tout nouveau financement et préserver l'emplacement réservation-fournisseur de la voie ainsi que
son séquestre jusqu'à la finalisation. L'échéance des créances **DOIT** être cette borne augmentée du paramètre épinglé du profil
`lane_claim_window_blocks`, un nombre non nul de blocs au moins égal à une époque de stockage payant, fixé au
financement. Une voie en cours de fermeture (Closing) **DOIT** n'être encaissée qu'à une hauteur finalisée connue, inférieure ou égale à l'échéance,
et **DOIT** n'être finalisée qu'à une hauteur finalisée connue, strictement supérieure à celle-ci ; une hauteur finalisée inconnue
**DOIT** faire rejeter les deux opérations. Un blocage de la finalité **DOIT** figer l'horloge de l'échéance ; le rattrapage
**PEUT** franchir l'échéance d'un seul coup, de sorte que la fenêtre **NE DOIT PAS** être promise après la reprise.
Le règlement **DOIT** accepter jusqu'à l'échéance les bons par ailleurs valides, qu'ils aient été
signés avant ou après la fermeture. Une fois la fermeture finalisée, les payeurs et délégués conformes
**DOIVENT** cesser de signer pour la voie et les fournisseurs conformes **DOIVENT** cesser d'admettre de nouvelles demandes.
La fermeture **NE DOIT PAS** être présentée comme une preuve de la date de signature. Les fonds déjà engagés dans la voie **DOIVENT**
rester réservés, à hauteur du plafond signé, jusqu'à l'échéance des créances ; l'exposition du payeur après la fermeture est
le budget non dépensé de la voie, et la révocation **NE DOIT PAS** en promettre l'annulation immédiate.
La finalisation **DOIT** rembourser exactement ce séquestre restant. La terminaison d'une réservation **NE DOIT PAS**
libérer des fonds encore alloués à une voie.
La suppression d'un objet par son propriétaire **DOIT** y apposer un marqueur de suppression dans le manifeste, arrêter les nouvelles lectures ordinaires et
libérer les octets réservés de l'objet à la prochaine limite de point de contrôle ; elle **NE DOIT PAS** modifier le loyer
qui court. L'expiration de la réservation **DOIT** arrêter le cours du loyer et les nouvelles lectures ordinaires à la fin de la durée. Les lectures en cours,
bornées, les audits et la réparation **DOIVENT** respecter leurs échéances financées ; les épingles payées **NE DOIVENT PAS**
prolonger la rétention indéfiniment. Une fois closes les créances et contestations en suspens, le protocole **DOIT**
régler les réparations de fautes selon la cause de la terminaison, rembourser les budgets de voie inutilisés, lever
les retenues qui peuvent l'être et autoriser l'élagage. Tout chemin terminal, y compris l'expiration ordinaire, **DOIT**
régler tous les droits valides et restituer au payeur le séquestre non alloué (y compris les économies inutilisées du budget de
remplacement) ; les réservations fermées ou abandonnées (Closed/Aborted) **DOIVENT** avoir un séquestre restant nul. Un tel
excédent **NE DOIT PAS** inclure des fonds encore soumis à des créances. Une perte irrécupérable **DOIT**
emprunter ce chemin d'échec et de compensation, sans prétendre qu'un remboursement restaure les données. Les clients
**DOIVENT** distinguer la suppression ou la révocation de clé de l'effacement des copies déjà obtenues par un lecteur
ou un validateur. On **NE DOIT PAS** prétendre que la tarification empêche la redistribution, hors du service, de copies
acquises. Le service **NE DOIT PAS** promettre de masquer les tailles, les horaires, les liens de propriété ou les schémas d'accès.

<small>Morceau 046 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R5.4k — Porte d'activation.** Le stockage payant **DOIT** rester désactivé tant que les limites d'encodage, de cryptographie,
de comptabilité, d'économie et de service de E.54 ne sont pas ratifiées et implémentées, et que les prémisses de placement et de réparation
de E.47 ne sont pas démontrées pour ce profil. Les versions de profil inconnues **DOIVENT** aboutir à un échec fermé (*fail-closed*). R5.4q
définit la seule exception.

- **R5.4q — Exception pour les réseaux de développement.** Un réseau de développement (devnet) dont le jeton n'a aucune
valeur **PEUT** embarquer l'extension avant E.54 uniquement si son runtime est compilé avec une option de compilation non activée par défaut,
réservée au développement, qu'aucun runtime, aucune spécification de chaîne ni aucune mise à niveau de runtime de testnet ou de mainnet
n'active ; un runtime compilé sans cette option **NE DOIT PAS** contenir la moindre partie de l'extension. Sur un tel
réseau, le profil actif **DOIT** porter une version explicite de développement non ratifiée, ses valeurs
provisoires **DOIVENT** être marquées comme non ratifiées et **NE DOIVENT PAS** entrer dans l'ensemble canonique de paramètres, et chaque
appel et chaque hook **DOIVENT** toujours rejeter un profil absent ou inconnu (R5.4p). La condition d'acceptation d'audit
de R5.4f **PEUT** être remplacée par un marqueur explicite d'absence d'audit sur chaque libération. Les résultats observés sur
un tel réseau **NE DOIVENT PAS** être cités comme preuves au titre de E.54 ou de E.47, ni comme une affirmation de disponibilité, de tarification,
de compensation ou de conformité.

**Structures de données**

- **R5.4l — Structures de données.** Les structures logiques `EpochTariff`, `CapacityDeclaration`,
`CapacityReservation`, `ServiceLane`, `ProviderCheckpoint`, `NamespaceManifest`, `PaidObject` et
`HeadReceipt`, les habilitations et les bons **DOIVENT** suivre l'annexe F.7. L'encodage de 34 octets de `DataRef` v1
et ses étiquettes de rétention **NE DOIVENT PAS** être réinterprétés comme des réservations ou des objets payants.

**Interfaces**

- **R5.4m — Interfaces.** Les interfaces de cycle de vie et de règlement sur la chaîne **DOIVENT** suivre l'annexe
G.4. Les clients hors chaîne **DOIVENT** prendre en charge la consultation du tarif et de la capacité, l'ouverture, la prolongation et le transfert de réservation, le financement de voies, l'écriture
et la suppression d'objets chiffrés auprès du groupe de fournisseurs, la récupération authentifiée de plages, la consultation et la mise à jour de tête avec
vérification des reçus, les preuves d'inclusion dans un point de contrôle et l'état des réservations. Une habilitation déléguée
**PEUT** autoriser un sous-agent ou une session à écrire dans la limite d'un quota d'octets borné de la réservation
du payeur et à lire dans la limite d'une part bornée de ses voies, sans détenir de fonds propres.
La recherche sémantique ou vectorielle privée **PEUT** s'exécuter côté client sur des objets d'index chiffrés. La recherche
ou l'inférence côté serveur sur une mémoire déchiffrée **DOIT** exiger un contrat de calcul et de confidentialité autorisé
séparément.

**Machine à états**

<small>Morceau 047 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R5.4n — Machine à états.** Réservation : `Pending → Active → Closing → Closed` ;
`Pending → Aborted` lorsque le placement échoue ; une assignation au sein d'une réservation active **PEUT** être `Repairing`. Objet (dans le manifeste) :
`Staged → Readable → Replicated → Tombstoned`, avec `Staged → Aborted` ; un objet portant un marqueur de suppression libère
ses octets à la prochaine limite de point de contrôle et ne revient jamais. L'activation d'une réservation **DOIT** être
l'assignation finalisée ; les états des objets **DOIVENT** suivre R5.4d ; la réparation **DOIT** suspendre les revenus pour
les intervalles non prouvés et soit achever une passation vérifiée dans le budget et l'échéance existants, soit fermer
avec remboursements. Un remplacement dont les conditions ne tiennent pas dans le budget **NE DOIT PAS** être accepté sans une
prolongation autorisée séparément. Les réservations en attente (Pending) et les objets préparés (Staged) **DOIVENT** avoir une expiration
bornée. La fermeture (Closing) **DOIT** préserver les preuves jusqu'à l'échéance bornée des créances et contestations ; les états Closed/Aborted
**DOIVENT** rejeter les nouvelles créances, les nouvelles écritures et les activations rejouées.

**Parcours de la mémoire d'un agent et modèle de coûts** *(non normatif)*

Les exigences ci-dessus sont rédigées pour les implémenteurs. Voici le même mécanisme vu du
côté d'un agent : ce qu'un agent peut faire avec des données, dans quel ordre, et ce que coûte chaque étape. Les prix de
l'exemple sont une illustration de calibrage dans la bande de référence de
agent-memory-storage-market.md ; E.54 et #1565 fixent le
tarif de lancement.

*Parcours.*

- **Tarification par époque.** Chaque validateur qui souhaite du travail de stockage payant vote un tarif et déclare les
octets encodés qu'il servira au tarif obtenu (R5.4d, R5.4e). Un seul vecteur tarifaire est inscrit sur la chaîne par
époque.

- **Réserver, une fois par portefeuille et par durée.** Le payeur ouvre une réservation avec un nombre d'octets, une durée et un
plafond de coût maximal ; la chaîne tire au hasard, parmi les déclarants, le nombre de fournisseurs prévu par le profil (six dans cette
illustration) et met le loyer sous séquestre. Il
n'y a pas d'aller-retour de confirmation : la déclaration valait consentement.

- **Financer les voies.** Une voie de service par fournisseur assigné (R5.4g). Par défaut, le SDK dimensionne les voies
pour au moins une lecture complète permettant la reconstruction, remboursée à la fermeture si elle n'est pas utilisée.

- **Déléguer.** Le portefeuille délivre aux clés de session des agents des habilitations comportant un espace de noms, un quota d'octets,
une part de voie et une expiration (R5.4b), ancrées dans les plafonds de dépense du portefeuille d'agent. Les sessions et les sous-agents
sont des habilitations, pas des réservations.

- **Écrire.** L'agent chiffre, encode et téléverse les fragments avec un bon cumulatif ; les reçus de garde
d'un seuil de reconstruction rendent l'objet lisible, ceux de tous les fournisseurs assignés le rendent
entièrement répliqué (R5.4d). L'engagement va dans le manifeste de l'espace de noms, pas sur la chaîne.

<small>Morceau 048 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **Mettre à jour et lire les têtes.** Une comparaison-échange (*compare-and-swap*) passant par le séquenceur du groupe renvoie un reçu de quorum
en un seul aller-retour ; une lecture de tête est la réponse de n'importe quel fournisseur, vérifiée par rapport à ce reçu et au
dernier point de contrôle (R5.4c). Ni l'une ni l'autre ne touche à la chaîne ou à une voie.

- **Point de contrôle.** Chaque fournisseur publie une racine par époque ; les agents peuvent récupérer des preuves d'inclusion, et
des reçus contradictoires constituent une faute objective (R5.4c, R5.4j).

- **Lire les corps, régler, fermer.** Les lectures de corps récupèrent des segments contre des frais de demande avancés ; les fournisseurs
encaissent les bons environ une fois par époque ; le loyer est libéré à chaque époque selon le calendrier de la chaîne (R5.4f) ;
la finalisation restitue les budgets de voie inutilisés (R5.4j).

*Composition des coûts.* Un portefeuille ne paie des frais de transaction sur la chaîne qu'à l'ouverture, au financement des voies, à la prolongation et
à la fermeture. Les écritures coûtent les frais de mise en place du tarif, par fournisseur. Les lectures de corps coûtent les octets acquittés plus
les frais de demande. Le loyer est prépayé sur les octets réservés, pour toute la durée. Les mises à jour et les lectures de tête ne coûtent
rien. Pour la mémoire d'un agent, l'ordre de grandeur est donc : frais de chaîne à l'ouverture, puis mise en place
par écriture, puis récupération, puis loyer. La mise en place par écriture est le seul poste qui croît avec le comportement de l'agent,
c'est pourquoi les SDK conformes regroupent les petits enregistrements en un seul objet par compactage.

*Illustration à un tarif de référence* (loyer d'environ 0,0167 FLOP par GiB encodé pour 30 jours, mise en place de
0,002 FLOP par fournisseur et par écriture, récupération d'environ 0,0167 FLOP par GiB servi, frais de demande de 0,0001 FLOP ;
six fournisseurs, codage 3 sur 6, environ 0,01 FLOP par extrinsèque ; ce n'est pas un barème) :

| Scénario | FLOP |
| --- | --- |
| 1 GiB de mémoire durable, 30 jours, dix lectures complètes, trente mises à jour de tête, une ouverture et une fermeture | 0,30 |
| 100 MiB d'espace de travail de session, 8 heures, dans une réservation existante | 0,014 |
| une note de 64 KiB écrite à chaque tour pendant 1 000 tours | 12 |
| les mêmes notes regroupées en 20 écritures de compactage | 0,24 |
| un mois d'agent typique : 50 MiB durables, 500 tours, 20 compactages, 100 petites lectures | 0,25 |

Un million d'agents typiques versent aux validateurs de l'ordre de 250 000 FLOP par mois à ce tarif, presque
entièrement en frais de mise en place : la mémoire est un service qui rend possible l'économie de l'inférence, pas une source de revenus.

*Où cela peut freiner les agents, et ce qui en borne l'effet.*

<small>Morceau 049 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **Pas de capacité à l'ouverture.** Lorsque la capacité déclarée est épuisée, une nouvelle réservation aboutit à un échec fermé (*fail-closed*), un
échec visible à l'ouverture plutôt qu'une perte silencieuse de données stockées ; le garde-fou de R5.4e relève le
tarif jusqu'au retour de la capacité, et les réservations existantes ne sont pas touchées.

- **Sauts de prix au renouvellement.** Ils sont bornés par le pas par époque et la bande de gouvernance (R5.4e) ; un portefeuille peut
aussi reprendre, par transfert, une durée moins chère (R5.4f).

- **Têtes périmées en cas de collusion.** Une majorité en collusion au sein d'un groupe de fournisseurs peut servir une tête
périmée jusqu'à ce que le prochain point de contrôle et sa fenêtre de grâce E.54 la révèlent, à un lecteur qui vérifie
par rapport aux points de contrôle ; un état critique peut être épinglé sur la chaîne,
et un conflit de reçus constitue une preuve ouvrant droit à confiscation (R5.4c, R5.4j).

- **Panne du séquenceur.** Les mises à jour de tête se bloquent jusqu'à l'échéance E.54, puis le basculement suit
l'ordre de génération ; les lectures ne se bloquent jamais (R5.4c).

- **Ni choix du fournisseur ni niveaux.** Un seul tarif, un placement aléatoire. Des profils peuvent être ajoutés au titre de E.54
si une demande apparaît ; la protection de R5.4d contre la manipulation de l'aléa est la raison de cette restriction.

- **Des fonds et un portefeuille.** Un agent sans FLOP ne peut pas ouvrir de réservation, mais il peut écrire et
lire au titre d'une habilitation délivrée par le portefeuille d'un opérateur, ce qui est la forme prévue pour les flottes.

<small>Morceau 050 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### Justification et sources (non normatif)

`D-0506` ne restreint la règle d'absence de frais de D-0412 que pour les objets applicatifs payants ; `D-0512` délimite sa
porte d'activation de façon à admettre un profil non ratifié sur les réseaux de développement (R5.4q). `D-0519` définit
la borne fixe de fermeture de voie, l'échéance des créances sur préfixe finalisé, l'exposition bornée après fermeture et
l'encaissement réservé au fournisseur. D-0524
remplace les plafonds cumulatifs par fournisseur par des écarts de position par emplacement et par tranche, en préservant les droits
historiques et en remboursant au payeur les écarts en échec ou perdus. Ses
sept vecteurs de régression constituent la base transmise à l'implémentation
pour le règlement du loyer et le corpus des chemins monétaires. Conception, exemples de prix,
hypothèses de menace et plan de validation :
agent-memory-storage-market.md et la
revue de l'économie et du trafic ; le guide du parcours et des coûts
côté agent est docs/storage/agent-memory.md. Les limites existantes de placement et
de disponibilité restent dans da-sovereign-validator-design.md
et prepublication-evidence.md. État de l'implémentation :
[annexe H.

Des contrats provisoires, non bornés, de comptabilité, d'autorité et de responsabilité historique sont délimités dans
paid-storage-proofs.md et dans
l'index d'attribution par exigence.
Ils supposent une validation authentifiée des événements et une progression explicite ; ils ne valent ni disponibilité physique,
ni sécurité du chiffrement déployé, ni raffinement de l'implémentation. L'exemple de remplacement `c=1, T=2, p/q=1/2`
met en évidence le défaut de l'ancienne règle des fournisseurs indépendants : 2 dus pour un séquestre de 1. Selon D-0524,
A gagne 1 pour `[0,1)` et B gagne 0 pour `[1,2)`, avec un remboursement nul après un service complet.
Les écarts par emplacement et par tranche conservent le financement quel que soit l'ordre des libérations ; tout intervalle contigu au sein d'une tranche s'écarte
de sa part rationnelle exacte de strictement moins d'une unité de base. Les contrats ne sont pas encore composés dans le théorème de synthèse du système (*capstone*).

<small>Morceau 051 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### 6. Primitives de la couche de base et autonomie des agents

#### 6.1 Primitives

La couche économique de FLOP est **Substrate, fondé sur des comptes et des nonces** (aucun UTXO). Les primitives disponibles :

| Primitive | Détail |
| --- | --- |
| Transferts de jetons | pallet_balances ; dépôt existentiel de 0,01 FLOP ; frais dynamiques |
| Multisignature | pallet_multisig ; ≤100 signataires |
| Mandataire / délégation d'autorité | pallet_proxy ; types Any / NonTransfer / Governance / Staking |
| Mise en jeu des validateurs et ensemble d'autorités | pallet_validators — l'unique source de vérité et la source de SessionManager et des autorités. Mise en jeu minimale validator_min_stake (fixe, D-0539) avec un plancher couplé à la valeur max(baseline, k·V_booked) ; mise en jeu propre uniquement (pas de mise en jeu déléguée) ; nouvelle sélection à chaque session, par classement selon la mise en jeu, de sièges égaux, conditionnée par un SLA objectif (§15.5). Il n'existe pas de pallet_staking. |
| Mise en jeu des mineurs | pallet_miner_staking ; sortie de mise en jeu en miner_unbonding_blocks, mise en jeu propre minimale min_miner_self_stake ; mise en jeu propre uniquement (les anciens miner_commission_cap_percent, pour la commission, et max_delegators_per_miner sont obsolètes) |
| Mise en jeu propre des opérateurs et pool communautaire de mise en jeu | opérateurs (validateurs et mineurs) : mise en jeu propre uniquement, sans délégation de mise en jeu par des tiers ni prélèvement de commission (miner_staking::delegate, validators::delegate et delegation-cap obsolètes) ; détenteurs non opérateurs : pool communautaire de mise en jeu, verrouillé pour une durée donnée, qui se partage l'affectation de récompense de bloc staker_share_ppt = 5 % entre 7 niveaux de durée de verrouillage, sans risque de confiscation (§9.1 R9.12, E.40) |
| Verrou temporel / acquisition progressive | pallet_vesting, work-vesting (R_p²), airdrop-vesting ; séquestre HTLC (§10) |
| Couche déclarative de conditions de dépense | Prédicats bornés de style Miniscript/Simplicity (signature · empreinte · verrou temporel · seuil) sur le modèle à comptes — composabilité comparable à celle des opcodes, sans moteur de script UTXO (§6.4) |

**Mise en jeu propre du mineur proportionnelle à la capacité (normatif).** La mise en jeu propre exigée du mineur **DOIT** être linéaire en
fonction du débit calibré, **sans plafond** (un plafond donne une espérance positive à la fraude par inflation des plus gros mineurs) :

```
exposure(B_p) = floor(B_p · L · σ_ppm / 10⁶) [G_n]
required_self_stake(B_p) = min_miner_self_stake + miner_capacity_stake_per_gflop · exposure(B_p)
```

<small>Morceau 052 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

où `B_p` est le plafond calibré en `G_n/s`, `L` =
`miner_stake_revocation_latency_blocks` = 604 800 et
`σ_ppm` = `miner_stake_surge_multiplier_ppm` = 1 250 000, de sorte que
chaque `G_n/s` de plafond porte 756 000 `G_n` d'exposition.
`min_miner_self_stake` = 10 000 FLOP, et
`miner_capacity_stake_per_gflop` = `VFY / 30,240,000` FLOP par
`G_n` d'exposition, arrondi par défaut à 33 068 783 068 unités de base. Exemple chiffré : un H100 à 400 000 `G_n/s`
exige 10 000 + 400 000 · 756 000 / 30 240 000 ≈ 20 000 FLOP, soit environ 0,025 FLOP par `G_n/s` de plafond au-dessus
de la base. Le coefficient protège contre la fraude par inflation de l'émission : la récompense supplémentaire réalisée sur la fenêtre
de litige `W` par un mineur qui déclare `X·B_p` est `r·(X−1)·B_p·W` (linéaire en `B_p`), si bien qu'un coefficient constant par `G_n/s`
suit le plancher de sécurité `k_min(EV) = ((1−p)/p)·(X−1)·P·W / B_total`. La forme de cette borne applicable à l'entrée des mineurs
figure à l'annexe C.1.

<small>Morceau 053 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**R6.1a — Cautions d'enregistrement parrainées.** Un parrain **PEUT** déposer la totalité de la caution d'enregistrement d'un mineur
ou d'un validateur, puis la compléter par la suite (annexe G.3). Le principal parrainé **DOIT** rester la propriété du compte du parrain
et y rester gelé : l'opérateur **NE DOIT PAS** pouvoir le transférer, s'en servir pour payer des frais, le placer
en retenue ou sous séquestre, ni l'utiliser pour garantir une autre mise en jeu. Il **DOIT** rester confiscable tant qu'il est actif ou en sortie de mise en jeu,
et **DOIT** n'être remboursé qu'au parrain, une fois la fenêtre de sortie de mise en jeu du rôle écoulée sur le
préfixe finalisé. Le principal parrainé actif **DOIT** compter dans l'exigence de mise en jeu propre du mineur énoncée ci-dessus
et dans le minimum effectif du validateur (§15.2) uniquement sur les runtimes compilés avec
`sponsored_self_stake_enabled` ; sur tout autre runtime, il ne sert que
de garantie, et l'enregistrement parrainé comme le complément **DOIVENT** être rejetés. Le compte du produit des confiscations
**NE DOIT PAS** déposer de principal comptant comme mise en jeu propre, puisque les confiscations subies lui seraient reversées ; tant qu'il
détient encore une position de parrain active antérieure à la règle, le runtime **NE DOIT PAS** créditer le moindre principal parrainé. Comme les gels se chevauchent au lieu de s'additionner, sur les runtimes où l'option est activée, le principal du parrain **DOIT** être le
seul gel de mise en jeu du compte du parrain : un compte détenant une mise en jeu propre, une délégation ou un gel de mise en jeu quelconque
dans l'autre pallet de mise en jeu **NE DOIT PAS** ouvrir ni accroître une position de parrain, et un compte de parrain **NE DOIT
PAS** ajouter de mise en jeu propre ni de délégation dans l'un ou l'autre des pallets de mise en jeu. Lorsqu'une chaîne en fonctionnement active la règle pour la première
fois, toute position active dont le parrain détient déjà un autre gel de mise en jeu **DOIT** être mise en quarantaine,
et aucun principal parrainé n'est crédité avant la fin de cette analyse, qui s'exécute par lots bornés à chaque bloc,
ni tant qu'une position en quarantaine reste active. Sur les runtimes où l'option est activée, un
enregistrement, propre ou parrainé, **DOIT** être rejeté tant que des positions de parrain issues d'un enregistrement
antérieur du compte sont actives, afin qu'une confiscation visant le nouvel enregistrement n'atteigne jamais les parrains de
l'ancien ; l'opérateur **PEUT** retirer une telle position après son déblocage finalisé, et **PEUT** lancer
la sortie complète de mise en jeu d'une position qui a survécu à son enregistrement. Sur les runtimes où l'option est activée, un validateur emprisonné **NE DOIT
PAS** revenir dans l'ensemble actif en dessous du minimum effectif : `un_jail`, comme `rejoin`, reconstitue d'abord
sa mise en jeu propre cautionnée à partir de son propre solde disponible. Sur les runtimes où l'option
est activée, une sortie de mise en jeu d'un parrain qui fait passer un
validateur actif sous le minimum effectif **DOIT** le renvoyer dans la file d'attente, et **DOIT** être rejetée si
cela faisait passer l'ensemble actif sous son minimum. Sur les runtimes où l'option est activée, le
désenregistrement d'un opérateur **DOIT** lancer la sortie de mise en jeu de ses positions de parrain actives. Le ratio de mise en jeu propre du
validateur pour la délégation native **DOIT** ne compter que la mise en jeu appartenant à l'opérateur. L'état et les événements de la chaîne
**DOIVENT** indiquer séparément la mise en jeu propre et la mise en jeu parrainée ; une caution parrainée ne crée aucun droit d'allocation (R8.4).

<small>Morceau 054 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 6.2 Autonomie des agents — fonctionner sans consensus par action

`pallet_session_keys` + `pallet_agent_wallet` permettent à un propriétaire de préautoriser un agent délégué avec un
plafond sur la durée de vie, des plafonds par transaction et par jour, une liste d'autorisation de pallets et de destinations, et un disjoncteur
(`circuit_breaker_window` / `circuit_breaker_tx_count` /
`circuit_breaker_flop_cap`). La durée de vie d'une clé de session **DOIT** être
≤ 864 000 blocs (`SessionKeysMaxDuration`). Cela ne correspond à environ 10 jours écoulés qu'à
la cadence cible ininterrompue de 1 s ; les blocs manqués ou retardés allongent la durée de vie écoulée.
Le plafond quotidien de chaque portefeuille est choisi lors de `create_wallet` ;
`agent_daily_cap_autonomous` est une valeur de scénario du simulateur,
pas un plafond valable pour tout le runtime.

- **R6.2a.** Dans ses limites, un délégué **DOIT** pouvoir agir sans consensus par action — seulement avec des
contrôles déterministes sur la chaîne — afin que les agents fonctionnent sans surveillance, en soumettant de façon asynchrone ; les validateurs ordonnent.

- **R6.2b.** Le propriétaire **DOIT** pouvoir révoquer à tout moment. Les dépenses **DOIVENT** être bloquées au
plafond de session (§11 INV-02), au plafond quotidien et par le disjoncteur ; une clé de session compromise **DOIT** être
bornée par ces plafonds. Les budgets quotidiens du portefeuille et de la session **DOIVENT** être remis à zéro à la première dépense effectuée
`agent_cap_window_blocks` (86 400 blocs) ou plus après la création du portefeuille
ou de la session, ou après la remise à zéro précédente. Cette dépense ouvre la fenêtre suivante ; cette remise à zéro
n'utilise pas la limite d'époque BABE.

- **R6.2c — Disjoncteur.** La fenêtre du disjoncteur est propre à chaque délégué et partagée entre ses sessions : elle
s'ouvre au premier `create_session` du délégué et, une fois écoulée, la fenêtre suivante s'ouvre à la
transaction suivante du délégué. Ses deux branches, nombre de transactions et dépense, se déclenchent indépendamment ; l'un ou l'autre déclenchement
**DOIT** verrouiller le rejet de toute transaction du délégué jusqu'à ce que la fenêtre se termine et se réarme automatiquement, et Root
**PEUT** le réarmer plus tôt au moyen de `force_reset_circuit_breaker`
(`pallets/pallets/session-keys/src/lib.rs::{check_and_update_circuit_breaker,is_circuit_breaker_tripped}`).

<small>Morceau 055 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 6.3 Modèle de transaction et d'état

FLOP conserve le **modèle à comptes** ; le passage à un modèle entièrement UTXO natif est **ratifié comme non adopté**.

- **Le parallélisme entre agents est gratuit** — des agents indépendants touchent des comptes disjoints ; le BFT-DAG ordonne
leurs blocs concurrents.

- **Au sein d'un même agent**, les transactions utilisent un unique nonce de compte `u32` monotone. Le runtime admet des nonces consécutifs
d'un même compte au sein d'un bloc (`pallets/runtime/zkverify/src/lib.rs::SignedExtra` utilise
`frame_system::CheckNonce<Runtime>`) ; les limites de transactions en cours sur une seule voie relèvent de la politique du client. Les implémentations
**DEVRAIENT** donner à chaque agent son propre compte (au moyen de `agent-wallet`) afin que le nonce ne sérialise que son propre
flux, et **PEUVENT** ajouter des nonces 2-D / parallèles (plusieurs voies par compte) pour supprimer le blocage en tête
de file ; les voies 2-D ne sont pas adoptées. Les sessions rendent la question en grande partie sans objet (§12.1) : une session en flux continu ne touche
la chaîne qu'à OPEN/SETTLE.

Un rail latéral de paiement UTXO reste une option pour un chemin critique réservé aux micropaiements à haute fréquence ; ce n'est pas un
second modèle d'état.

#### 6.4 Pool collaboratif et composition

La primitive de séquestre (« mettre des fonds en commun et collaborer ») est livrée sous la forme de `pallet_compute_channel` (§12.1) : un
séquestre à deux parties (agent↔mineur) dont le versement est conditionné à un verdict de règlement ou de litige, avec
remboursement obligatoire à l'expiration du délai et conservation de chaque entrée de séquestre entre les versements nets aux mineurs, les remboursements
aux acheteurs, les brûlages ou pénalités réacheminées, les affectations d'audit cumulées et les fonds encore détenus pour des canaux
non réglés. Les affectations d'audit cumulées comprennent à la fois les frais d'audit payés et la réserve d'audit non dépensée ; ajouter
de nouveau les frais d'audit compterait deux fois cette affectation. La caution à terme est une source de fonds distincte
et possède son propre registre de conservation. Telle est la primitive de séquestre généralisable.

- **R6.4a.** Un séquestre **DOIT** conserver les fonds, ne verser que sur quorum ou verdict, ou par remboursement à l'expiration du délai, tenir les comptes
par participant, et ne jamais laisser une seule partie retirer le pool.

La généralisation à `N` parties (fonds partagés, répartition programmable par quorum) et la distribution MPP d'une session
entre plusieurs mineurs sont des travaux futurs ; d'ici là, composer `multisig + treasury` ou un HTLC 1:1. La cible de composition
plus large consiste en trois couches déclaratives, bornées et préservant la conservation des fonds : des conditions de dépense composables
(style Miniscript — livrées), des habilitations atténuables (style UCAN/macaroon, généralisant les clés de session
du §6.2 — à venir) et un séquestre multipartite à terminaison garantie (style Marlowe — la primitive ci-dessus).

<small>Morceau 056 — traduit à la main, sans achat.</small>

#### 6.5 Primitives cryptographiques et comptes

Les primitives sur lesquelles reposent toutes les autres sections, fixées en un seul endroit. Critiques pour le consensus : une modification ici est
une modification d'encodage ou de solidité (§14.1).

**Comptes.**

- **R6.5a.** Un compte est un `AccountId` de 32 octets, encodé en SS58 pour l'affichage sous le
`SS58Prefix` de la chaîne (42 sur tous les réseaux FLOP, R9.8). Les extrinsèques désignent les comptes par
`MultiAddress<AccountId, ()>`. Les réseaux se distinguent par leur empreinte de genèse, non par l'encodage des adresses ; une
déclaration hors chaîne qui autorise un mouvement de valeur (par exemple une déclaration de réclamation de genèse) **DOIT** donc lier le
réseau par son empreinte de genèse ou son identifiant de chaîne.

- **R6.5b.** Un compte **DOIT** détenir au moins le dépôt existentiel (`EXISTENTIAL_DEPOSIT` = 0,01 FLOP), faute de quoi il est
supprimé. Les soldes portent 18 décimales et sont des nombres entiers d'unités de base de 10⁻¹⁸ FLOP.

- **R6.5c.** Les transactions d'un même compte se sérialisent sur un nonce `u32` monotone (§6.3) ; un agent délégué
**DEVRAIT** détenir son propre compte, pour que sa suite de nonces soit indépendante. Le runtime **DOIT** admettre
des nonces consécutifs d'un même compte dans un bloc ; une limite à une seule file de transactions en cours relève de la politique du client, non
d'une contrainte du runtime (`frame_system::CheckNonce<Runtime>`).

**Schémas de signature.** Le type de signature du runtime est `MultiSignature` (signataire `MultiSigner`), qui admet
**sr25519**, **ed25519** et **ecdsa/secp256k1**. L'usage par rôle est fixé :

| Où | Schéma | Notes |
| --- | --- | --- |
| Transactions de la chaîne / comptes | sr25519 (via MultiSignature) | le choix par défaut ; ed25519 et ecdsa sont aussi acceptés |
| Attestation de validateur (ValidatorAttestation) | sr25519 | une signature par validateur, sur le contenu à signer encodé en SCALE (§3.6, ann. F.2) |
| Clé d'enclave de session (feuille de transcription de chaque tour) | sr25519 | l'enclave_key de 32 octets, attestée par RA-TLS une seule fois à open_channel ; l'agent cosigne le reçu (§12.1b) |
| HTLC — jambe Bitcoin | secp256k1 | P2SH/Taproot natif (§10.2) |
| HTLC — jambe NEAR | ed25519 | un compte NEAR est un compte FLOP à part entière, flop_account = SS58(derived_pubkey) ; le MPC de NEAR signe aussi en secp256k1 pour les chaînes contrôlées par NEAR (§10.2) |

- **R6.5d.** La résistance post-quantique est **hors périmètre** (§12.4) : un adversaire quantique à grande échelle casse
sr25519/ed25519/secp256k1 (Shor) et divise par deux la sécurité de SHA-256 face à la recherche de préimage (Grover). La limite est
explicite, non passée sous silence.

**Fonctions de hachage.** Chacune est attachée à son rôle ; ne pas les substituer :

<small>Morceau 057 — traduit à la main, sans achat.</small>

| Hachage | Sert à |
| --- | --- |
| BlakeTwo256 | hachage des blocs, de l'état et des extrinsèques (Hashing du runtime) ; task_hash = blake2_256(…) (ann. F.1) |
| SHA256 | la préimage report_data qui lie le rapport d'attestation (§3.3) et le verrou à empreinte HTLC H = SHA256(s) (§10) |
| keccak256 | les empreintes de déclarations d'agrégation, rassemblées en racines de Merkle par domaine (§3.6) |
| Merkle (feuilles BlakeTwo256) | l'accumulateur de transcription de session (§12.1b, ann. F.3) ; dm-verity utilise son propre arbre de Merkle à blocs de 4 Ko (§3.3) |

- **R6.5e — Séparation de domaines.** Un contenu signé ou haché **DOIT** être séparé par domaine, pour qu'une signature
ou un engagement issu d'un contexte ne puisse pas être rejoué dans un autre : la feuille de transcription lie
`channel_id ‖ turn_index` (§12.1b), `task_hash` v1 s'ouvre sur l'étiquette `"FLOP/POUI/TASK"`, un octet de
version et `genesis_hash` avant ses champs (ann. F.1), et `report_data` lie le tuple complet
`(task_hash, gn_weight, …, tee_type)` (§3.3).

#### Justification et sources (non normatif)

Provenance : `D-0513` (préfixe SS58 42 sur tous les réseaux ; les réseaux se distinguent par leur empreinte de genèse, R6.5a),
`D-0408` (système unique de mise en jeu des validateurs), `D-0413` (plancher de mise en jeu couplé à la valeur), `D-0416`
(rotation ordonnée par mise en jeu), `D-0417` (couche déclarative de conditions de dépense, UTXO non adopté), `D-0418`
(mise en jeu du mineur proportionnelle à la capacité), `D-0541` (taux de mise en jeu de capacité ancré à 400 000 `G_n/s` par
H100 ; formule inchangée), `D-0403` (les sessions comme
première instance de la primitive de séquestre), `D-0530` (mise en jeu propre de l'opérateur uniquement ; abandon de la délégation et
des commissions ; pool communautaire de mise en jeu de 5 %, verrouillé dans la durée).

Raison d'être du terme de capacité : il tient lieu, pour l'instant, de l'exigence de R3.5b selon laquelle la garantie couvre
l'exposition. Le rôle de la caution est de rendre toute déviation non rentable
(règles économiques). Lacunes connues de ce substitut : l'exposition en valeur
par mineur n'est pas suivie ; la justification ci-dessus par la fraude à l'émission n'atteint pas les sessions payantes, qui
ne rapportent aucun crédit public (R11.2b) mais portent une exposition de séquestre ; et le règlement coopératif est définitif dès que
le payeur cosigne, sans contestation ultérieure. D-0549 (décidé dans son orientation, dimensionnement ouvert) applique R3.5b directement, comme
E.62.

Fondements :
agent-composition-primitives.md,
agent-token-lifecycle.md,
model-selection-pricing-inference.md,
miner-capacity-stake-calibration.md. Les chemins de verrouillage et de
réarmement de R6.2c ont un modèle borné dans
`reference_session_circuit_breaker.qnt`. Un lot
atomique englobant qui échoue après l'appel déclencheur annule le verrouillage avec lui ; c'est accepté, puisque
l'appel hors limite ne s'exécute dans aucun des deux cas et qu'un délégué n'y gagne rien qu'il n'aurait pu obtenir en
restant sous les limites. Antériorités :
Miniscript, Simplicity, Clarity, Marlowe, ressources Move, UCAN. État :
annexe H.

<small>Morceau 058 — traduit à la main, sans achat.</small>

### 7. Calibration matérielle et dérive

```
C_ceiling = Σ_s n_s C_sku(s)
C_emp (miner-proposed; accepted iff floor(C_emp · Δblocks · u_min / 10⁶) ≤ Σ G_job)
C_hard = min(C_emp, floor(C_ceiling · d_hard / 10⁶))
C_effective ≔ C_emp (SOFT)
min(C_hard, floor(C_ceiling_current · d_hard / 10⁶)) (HARD)
```

`Σ G_job` est le travail de référence vérifié, en `G_n` entiers ; `Δblocks` mesure des secondes sur la base de temps
de 1 s par bloc, si bien que `C_emp`, `C_ceiling` et `C_effective` sont des débits en `G_n/s`. Le plafond accepté
donne aussi `B_p = C_effective · 86,400` en `G_n/day` pour l'acquisition progressive par le travail. L'adaptateur de mise en jeu des mineurs
divise `B_p` par 86 400 s/jour avant d'appliquer son coefficient de mise en jeu de capacité ; les portes de crédit de la PoI et des
sessions lisent le débit instantané `C_effective`. La porte PoI directe existante compare un
décompte de travail par preuve à ce débit, sans facteur de durée ; son incohérence dimensionnelle est
consignée dans l'audit des unités du ticket #1597. Ici, `u_min ≔`
`calibration_min_utilization_ppm` et
`d_hard ≔` `calibration_provisional_discount_ppm`.
`C_effective` est le plafond activé. `C_hard` est le plafond stocké du niveau HARD ; au renouvellement, le plafond
d'inventaire gouverné en vigueur peut le resserrer, mais pas le relever. Le mineur propose `C_emp` ; la porte de travail
arrondit l'exigence à l'entier inférieur avant de comparer, et accepte tout plafond que la rafale couvre. Elle n'exige pas le
plus grand de ces plafonds : une déclaration plus basse est donc acceptée (la lacune M13, sous-déclaration à la calibration).

<small>Morceau 059 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 7.1 Entrée — rafale de banc d'essai

**R7.1.** Un mineur **PEUT** entrer après une rafale, chronométrée par la chaîne, de tâches de calibration
émises de façon indépendante et dont l'exactitude a été vérifiée. Chaque justificatif **DOIT** lier le mineur, l'empreinte de la tâche, le travail attendu, les blocs
d'émission et de résolution, l'identifiant du paquet et l'engagement sur la sortie ; il **DOIT** avoir été émis au plus tôt au début
déclaré de la rafale et **DOIT** être consommé une seule fois.

**R7.1a.** `accept_benchmark_burst` **DOIT** refuser, à échec fermé (*fail-closed*), dans les cas suivants : un plafond nul ; moins de
`calibration_min_verified_jobs` tâches ; une fenêtre plus courte que
`calibration_min_burst_blocks` ; des justificatifs périmés ou non vérifiés ;
un travail vérifié inférieur à `floor(C_emp · Δblocks · u_min / 10⁶)` (le plafond empirique, non `C_effective`) ;
une mise en jeu propre proportionnelle à la capacité insuffisante pour `C_effective` ; ou un plafond initial déjà accepté depuis moins de
`calibration_min_recalibration_interval_blocks`.
Le dépôt de capacité **DOIT** être présent avant l'activation du plafond.

- **Niveau SOFT** — sans inventaire de GPU attesté ; le plafond est borné par le travail empirique
et par la mise en jeu de capacité, et il
s'accompagne du multiplicateur de pointe et de l'exposition aux contrôles inopinés (`soft_tier_spot_check_rate_ppm`).

- **Niveau HARD** — l'attestation lie jusqu'à
`calibration_max_gpu_inventory_entries` entrées
`(SKU,count)` distinctes. Le plafond de l'hôte est la somme des plafonds gouvernés par appareil, réduite de
`calibration_provisional_discount_ppm`, puis bornée
par le débit empirique.
**R7.1b.** Un inventaire attesté auquel manque le plafond gouverné d'un SKU **DOIT** être refusé à échec fermé et **NE DOIT PAS**
être rétrogradé en SOFT. Les entrées d'inventaire **DOIVENT** être mises sous forme canonique par SKU.

**R7.1c.** La calibration se fait par hôte de mineur. `C_emp` comprend, une seule fois, tous les GPU rattachés ainsi que la mise en lots et la concurrence
de production ; il **NE DOIT PAS** être multiplié par le nombre de GPU, de canaux ou de sessions, ni par la taille des lots.

**R7.1d.** Un plafond effectif SOFT **NE DOIT PAS** dépasser
`calibration_max_soft_cap_gn_per_sec`. L'acceptation et
le renouvellement l'appliquent. Les plafonds SOFT stockés qui le dépassent sont abaissés une fois, à son introduction ; c'est la seule
exception au bail gelé de R7.2. Tant que #1597 n'a pas corrigé les unités du chemin PoI direct, le plafond d'efficacité
que ce chemin applique à un plafond SOFT **DOIT** être `min(cap, MinGnWeightPerProof − 1)`, de sorte qu'aucun plafond SOFT ne puisse franchir
le plancher de travail par preuve du chemin PoI direct. La validation des sessions de canal utilise le plafond entier (D-0553).

<small>Morceau 060 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**R7.1e.** Les canaux simultanés **DOIVENT** se partager le plafond de leur mineur. Un canal **DOIT** réserver un débit positif
au moment où il devient ouvert, et l'ouverture **DOIT** être refusée à échec fermé, sauf si les réservations non échues du mineur, augmentées de ce
débit, ne dépassent pas le plafond en vigueur du mineur. Tout chemin de règlement **DOIT** borner le travail du canal par
`min(reserved rate, current cap) × session_blocks`. Une réservation échoit à la fin de la fenêtre d'exécution du canal
ou au bloc qui suit sa clôture définitive, selon ce qui arrive en premier. Le débit est celui que le mineur
a déclaré par canal, à défaut la totalité de son plafond en vigueur ; un débit déclaré **NE DOIT PAS** être réduit pour tenir dans le plafond. Le
mineur désigné **PEUT** libérer la réservation d'un canal ouvert, ce qui ramène à zéro l'allocation de ce canal.
Une acceptation initiale ou un renouvellement **DOIT** être rejeté si son plafond est inférieur à la fois aux réservations en cours du mineur
et au plafond qu'il détient déjà. La borne porte sur l'allocation réglée, intégrée sur la fenêtre réservée de chaque
canal, non sur le travail physique simultané : un canal **PEUT** être réglé après l'échéance de sa
réservation, dans la limite de l'allocation de la fenêtre qu'il avait réservée.
Les canaux admis avant cette règle conservent l'allocation admise et réservent leur débit d'instantané, inchangé,
jusqu'à l'échéance de leur fenêtre. Le débit de livraison contractuel d'un canal à terme **DOIT** tenir dans son débit
réservé.

**R7.1f.** Une ouverture que le mineur n'a pas signée (un simple `open_channel`) **DOIT** rejeter une fenêtre de SLA supérieure à
`channel_max_unconsented_session_blocks` et **DOIT** mettre sous séquestre
au moins `reserved rate × max(window, 1) ×`
`channel_unconsented_reservation_tariff`, en rejetant
tout dépassement arithmétique. Les offres signées par le mineur, les ouvertures sans permission acquittées et les enchères à terme adjugées en sont
exemptées. Le tarif est `floor(miner_capacity_stake_per_gflop × miner_stake_surge_multiplier_ppm / 10⁶)`,
à parité avec la mise en jeu de capacité du mineur par `G_n` (D-0544). Le séquestre est un paiement minimal de capacité, non
une garantie remboursable : un règlement coopératif le verse en entier au mineur, et une clôture unilatérale retient
`refund_penalty_phi_percent` de la partie inutilisée sur le remboursement de l'agent. Un canal ouvert qui atteint son
échéance sans avoir été réglé est remboursé en entier par `timeout`.

*Le niveau SOFT est le chemin sans TEE (§3.2, R3.2) ; sa politique de règlement et de litige de bout en bout relève de E.33.*

<small>Morceau 061 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 7.2 Plafond renouvelable

**R7.2.** Un plafond accepté est un bail de
`calibration_lease_blocks`. À la limite exacte de l'expiration, tous les consommateurs
— enregistrement, PoI, mise en jeu et acquisition progressive, canal de calcul — **DOIVENT** refuser à échec fermé.
`renew_benchmark_cap` exige au moins
`calibration_renewal_min_verified_jobs` tâches fraîches à usage unique,
émises au moment du déclencheur de renouvellement déclaré par le mineur ou après. Ce déclencheur **NE DOIT PAS** être dans le futur
ni plus ancien que
`calibration_renewal_max_age_blocks`. Leur travail vérifié
cumulé **DOIT** couvrir
`floor(C_effective × max(1, current_block − renewal_trigger) × u_min / 10⁶)`.
Le nombre de tâches **NE DOIT PAS** suffire à lui seul à renouveler un plafond. Aucun renouvellement réussi **NE DOIT** augmenter la capacité
empirique ni la capacité effective par rapport aux valeurs stockées juste avant ce renouvellement.
Un relèvement ultérieur du plafond gouverné d'un SKU ne rétablit pas la capacité perdue lors d'un renouvellement antérieur ;
une augmentation de capacité exige une nouvelle acceptation initiale selon le §7.1.

Le plafond effectif accepté **DOIT** rester gelé pendant la durée de son bail. Une modification du plafond gouverné d'un SKU
**NE DOIT PAS** altérer ni désactiver silencieusement un plafond déjà accepté. Le plafond modifié s'applique au
prochain renouvellement versionné ou à la prochaine acceptation initiale, où il ne peut que resserrer la capacité renouvelée.

Le Dyno fixe en trois phases est supprimé. Il n'existe ni plafond hérité de substitution ni chemin de finalisation forcée par la
gouvernance. La dégradation statistique sur fenêtre longue, avec rétrogradation, reste E.22 ; d'ici là, le renouvellement prouve que
l'exécution reste correcte, la vivacité et un débit minimal sur fenêtre courte, mais il ne relève pas le plafond et ne le
réestime pas statistiquement.

<small>Morceau 062 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 7.3 Dérive et recalibration

La détection de la dérive s'appuie sur des tâches canaris (graine fixe, réponse connue) passant par le moteur de tâches synthétiques, qui contrôlent
l'*exactitude* (elle détecte la SDC et la triche sur la précision — INT4 change les sorties à nombre d'opérations égal) et le *temps*
(bridage). Le canari d'exactitude lui-même est en service (§8.1) ; la couche statistique — ligne de base EWMA +
cartes de contrôle → recalibration en cas de franchissement, et un plafond de vraisemblance MLPerf — est conçue (E.22).

**R7.3.** Le superviseur du mineur **DOIT** demander le renouvellement après chaque redémarrage du processus ou de l'hôte, après chaque reconnexion à la chaîne, et
lorsqu'il reste un jour de bail. Un hôte inchangé dont le bail a expiré **PEUT** se rétablir avec le paquet de renouvellement.
Quand l'inventaire `(SKU,count)` ou l'empreinte de l'appareil, du pilote ou du micrologiciel change, le plafond antérieur **DOIT**
être invalidé et une nouvelle rafale du §7.1 **DOIT** être menée à terme. Des canaris de renouvellement manqués font expirer le plafond.
Les sessions ouvertes conservent,
comme borne supérieure, le plafond et la version de leur instantané ; un renouvellement versionné ultérieur peut resserrer le règlement, et les nouvelles
sessions utilisent la dernière `calibration_version`.

L'émetteur indépendant de tâches fantômes **DOIT** entretenir une réserve de calibration, indépendamment de la demande organique :
64 tâches pour un hôte sans plafond stocké, et huit pour un hôte qui en a un. Une acceptation déclenchée par le mineur
n'autorise pas un travail choisi par le mineur. Le remplacement initial est limité en fréquence ; le renouvellement ne l'est pas, parce qu'il consomme
des justificatifs frais et ne peut pas augmenter la capacité.

La dérive et la triche **DOIVENT** être distinguées par leur signature : la dérive est lente, monotone,
corrélée à la température, avec des *sorties correctes* ; la triche est un changement brusque, des sorties fausses, ou un débit supérieur
au plafond attesté. **Ajustement de latence :** `Adjusted_G_n = G_n · clamp(target/actual, 0.5, 1.5)`
(suivi ; la pondération des récompenses relève de E.22).

<small>Morceau 063 — traduit à la main, sans achat.</small>

#### Justification et sources (non normatif)

Provenance : `D-0405` (`G_n` mesuré), `D-0418` (mise en jeu de capacité), `D-0433` (entrée rapide,
plafond renouvelable, revalidation au fil du cycle de vie), `D-0542` (réservations par mineur, plafond SOFT), `D-0543` (ouvertures non signées bornées, renouvellements qui ne réduisent pas), `D-0544` (tarif des ouvertures non signées à parité avec la mise en jeu de capacité), `D-0553` (plafond SOFT de 10 M derrière l'écrêtage de la PoI directe). Alignement du runtime :
`hw-calibration::{accept_benchmark_burst,effective_cap,discounted_cap,renew_benchmark_cap}`
utilise le plafond empirique pour la porte de travail initiale, et le plafond effectif, qui dépend du niveau, pour la caution et le
renouvellement. Aux planchers gouvernés, 64 tâches × 1 000 G sur 600 blocs admettent au plus `C_emp = 213` ; le travail
exigé est de 63 900 G, donc 64 000 G suffisent. Nomenclature chiffrée du matériel d'un mineur :
validator-miner-hardware-costs.md,
gn-unit-audit.md. Littérature sur les détecteurs
de SDC et de dérive : arXiv:2502.12340, arXiv:2605.04213, arXiv:2604.10390. Formel :
`FlopSpecs/CalibrationFastPath.lean`,
`FlopSpecs/CalibrationDrift.lean`,
`FlopSpecs/Calibration.lean`. Ouvert : E.22
(dégradation statistique, comptage tenant compte du cache, données MLPerf).
État : annexe H.

### 8. Acquisition progressive conditionnée à la performance

```
R_p ≔ min(G_n_actual / B_p, 1) ∈ [0, 1]
UnlockRate = R_p² (R_p = 0.5 → unlock 0.25)
Blackout: capacity < 10% for blackout_revoke_blocks continuous blocks  →  grant revoked (1.0× slash)
```

- **R8.1.** Une attribution à acquisition par le travail créée par `create_grant` **DOIT** prendre pour `B_p` sa base de calibration
du §7, finalisée et non nulle, relevée à la création de l'attribution ; `force_create_grant`, réservé à Root, contourne ce
contrôle et prend toute base non nulle fournie par l'appelant (annexe H). Son taux d'engagement **DOIT** être écrêté à 1 avant d'être élevé au carré, de sorte que
`R_p ≔ min(G_n_actual / B_p, 1) ∈ [0, 1]` ; le taux de déblocage **DOIT** être le `R_p²` convexe
(la sous-performance est pénalisée plus que linéairement ; `R_p² ≤ R_p`).

- **R8.2.** Une interruption continue de capacité sous 10 % pendant
`blackout_revoke_blocks` **DOIT** révoquer l'attribution (confiscation de 1,0×).

<small>Morceau 064 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 8.1 Moteur de tâches synthétiques (tâches fantômes)

Pour un mineur de niveau HARD, le validateur meneur injecte des « tâches fantômes » (*Ghost Tasks*) chiffrées, scellées pour la clé TEE
du mineur. Elles sont conçues pour être indiscernables des tâches réelles avant l'exécution, si bien que le matériel attesté
doit rester opérationnel (c'est aussi le mécanisme du niveau HARD contre le partage de temps, §2.4, et le canari d'exactitude, §7).
Un mineur SOFT n'a pas de clé TEE ; la remise de ses défis, la liaison à son identité et son éligibilité au plancher de demande font
partie du profil SOFT non résolu (E.33) : la garantie de tâche scellée ne s'applique donc pas à ce niveau.

- **R8.1a.** Les tâches fantômes sont à graine fixe et à réponse connue. Un résultat *incorrect* **DOIT** ne rien achever
et appliquer une **confiscation bornée sur le séquestre** (`OnGhostTaskFailed`) — délibérément *pas* le chemin de fraude de la PoI,
confiscation de 100 % + liste noire, afin qu'une dérive passagère ne soit pas traitée comme une fraude. Un résultat *correct*
achève la tâche ; une échéance manquée la fait expirer.

- **R8.1b.** Les tâches fantômes échouées **DOIVENT** brûler ou réaffecter les jetons en cours d'acquisition qu'elles conditionnent.

L'émission chiffrée, l'injection automatique au plancher de demande et le canari d'exactitude à réponse connue forment le cœur
du moteur ; la discrimination statistique entre dérive et triche et la recalibration déclenchée par les canaris relèvent du §7 / de E.22.

#### 8.2 Conversion de l'ère T et acquisition progressive des airdrops

##### Exigences

- **R8.3 — Offre de conversion.** L'activité de l'ère T **DOIT** ne distribuer que la
`genesis_supply` existante : la conversion **NE DOIT PAS** créer d'émission supplémentaire ni
financer deux fois une allocation. Chaque allocation de mineur, de validateur et d'agent **DOIT** être prélevée uniquement sur
son propre pool, `genesis_miner_airdrop`,
`genesis_validator_airdrop` ou
`genesis_agent_airdrop` ; les cohortes **NE DOIVENT PAS** se subventionner entre elles.
La `genesis_reserve` n'est pas un pool d'airdrop de l'ère T.

- **R8.4 — Éligibilité à la conversion.** Une attribution du faucet, une caution parrainée ou un solde transféré **NE DOIT PAS**
créer à lui seul un droit à allocation ; le solde détenu de l'ère T et la taille de la mise en jeu **NE DOIVENT PAS** être des termes du score.
Le score des agents **DOIT** découler de la dépense réglée en canaux de calcul, et celui des mineurs des FLOP effectifs servis
et vérifiés par la PoI ; le nombre de tâches achevées et les jours d'activité **NE DOIVENT PAS** être des termes du score.
Un compte signalé pour fraude **DOIT** recevoir une allocation nulle, sauf si son signalement est levé avant le
verrouillage de la spécification de genèse ; il **NE DOIT PAS** recevoir de crédit partiel tant qu'il est signalé.

<small>Morceau 065 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R8.5 — Instantané.** La conversion **DOIT** utiliser l'activité de l'ère T arrêtée au plus tard à une hauteur d'instantané
finalisée et ratifiée par la gouvernance. L'allocation par compte et son empreinte **DOIVENT** être publiées avant le
verrouillage de la spécification de genèse ; l'instantané **DOIT** rester révocable et corrigeable jusqu'à ce
verrouillage. L'instantané **DOIT** identifier, pour chaque compte, la cohorte, l'activité, le signalement de fraude et l'identité de grappe ;
l'allocation publiée **DOIT** lier les entrées utilisées pour filtrer et noter chaque compte. L'état finalisé de la
chaîne de l'ère T, le fichier d'allocation, le fichier des paramètres de conversion et leurs empreintes **DOIVENT** constituer la
preuve de référence.

- **R8.5a — Durée de la saison.** La durée de la saison de l'ère T est la valeur de configuration du testnet
`era_t_season_blocks`, dont la valeur par défaut est aussi le maximum ; la gouvernance
**PEUT** ratifier une hauteur d'instantané plus précoce, si bien qu'une saison peut être plus courte. Les trois pools de conversion de
R8.3 **NE DOIVENT PAS** varier avec la durée de la saison : le pool de chaque cohorte est fixe et il est alloué sur
l'activité éligible de la cohorte pendant la saison réelle, selon R8.4 et la règle de score et d'agrégation
que E.38 laisse ouverte. La durée de la saison **NE DOIT PAS**
modifier la taille d'un pool ni les frontières des cohortes. Atteindre la fin de la
saison **NE DOIT PAS** autoriser à lui seul un versement : la conversion **DOIT** toujours utiliser l'instantané finalisé et ratifié par la
gouvernance de R8.5, dans la fenêtre configurée, et seule l'activité éligible jusqu'à cette
hauteur **DOIT** compter. Une saison plus courte **NE DOIT PAS** déplacer un reliquat non alloué d'une cohorte à l'autre.

- **R8.6 — Arrivée des attributions.** Une allocation d'airdrop de l'ère 0 **DOIT** entrer comme un solde de genèse financé, gelé par une
attribution `pallet_airdrop_vesting` ; la création de l'attribution **NE DOIT PAS** émettre une seconde fois la même allocation. Le
niveau de l'attribution **DOIT** être Miner, Validator ou Agent, en accord avec la cohorte d'allocation du compte.

<small>Morceau 066 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R8.7 — Calendrier de déblocage.** Une attribution Miner **DOIT** débloquer `⌊P/4⌋` de son principal `P` à son bloc
de départ. Le reste **DOIT** n'être débloqué que contre du crédit de déblocage : un FLOP de principal pour chaque FLOP que le
compte bénéficiaire reçoit de l'une de deux sources. La première est son paiement, en tant que mineur du canal,
pour une session de canal de calcul réglée par `settle` (R12.1a), par le règlement adossé à un certificat d'un
canal `CertificatePremium` (`certificate_settle`) ou par `force_settle → finalize` (R12.1d). Un
paiement **DOIT** ne compter qu'une fois son bloc de règlement finalisé et
`channel_dispute_window_blocks` écoulés depuis ce bloc sans
litige pour fraude confirmé contre la session (ce crédit de déblocage d'airdrop, libellé en paiements, est régi
par le §8.2 ; il est distinct du crédit de travail public en `G_n`, des accumulateurs de récompense et du `work-vesting`
interdit par le §11.2, R11.2b). La seconde est sa part de la jambe des mineurs de la récompense
de bloc (`miner_share_ppt`, §9), telle qu'elle est effectivement émise au profit du compte bénéficiaire lors
d'une distribution de récompense de bloc. Une telle part **DOIT** compter une fois le bloc de distribution finalisé.
Chaque somme reçue **DOIT** compter une seule fois. Les jambes des validateurs, des agents et de la mise en jeu de la récompense de bloc, la
subvention Labs/Foundation, les frais de transaction et les pourboires, les paiements de disponibilité à terme, les remboursements,
les pénalités et les cautions de litige **NE DOIVENT PAS** produire de crédit. Le montant débloqué d'une attribution Miner est
`min(P − S, ⌊P/4⌋ + credit)`, où `P` est le principal de l'attribution à sa création, qui ne change jamais,
et `S` le total du principal qui lui a été confisqué par la suite (R8.8) ; l'attribution n'a pas de bloc de fin, et
le principal non encore débloqué **DOIT** rester gelé.
Une attribution Validator **DOIT** se débloquer linéairement, à partir de son bloc de départ, sur
`validator_unlock_duration_blocks` (cinq intervalles de division par deux) ;
le bloc de départ d'une attribution de genèse est le bloc 0. Son montant débloqué au bloc `t` est
`min(P − S, ⌊P · min(t − start, L) / L⌋)`, où `L` est cette durée, `P` le principal de l'attribution à sa
création et `S` le total du principal qui lui a été confisqué par la suite selon R8.8. Débloquer une attribution ne lève que
son gel d'acquisition : cela **NE DOIT PAS** faire sortir de la mise en jeu, et la mise en jeu propre engagée **NE DOIT PAS** être retirée en dessous
de la borne de R15.7a (§15).
Les attributions Miner et Validator **NE DOIVENT PAS** utiliser d'ajustement à la performance.
Une attribution Agent **NE DOIT** débloquer aucun principal à son bloc de départ, et elle n'a pas de bloc de fin. Elle
**DOIT** ne se débloquer que contre du crédit de dépense : un FLOP de principal pour trois FLOP de sa partie
verrouillée (R8.8) dans le `payable` (annexe F.3, le montant brut du règlement avant l'affectation à l'audit)
d'une session réglée par `settle`, par `certificate_settle` ou par `force_settle → finalize`. Un
`payable` **DOIT** ne compter qu'une fois son bloc de règlement finalisé,
`channel_dispute_window_blocks` écoulés depuis ce bloc, et
tous les litiges pour fraude ouverts contre la session dans cette fenêtre résolus sans qu'aucun soit confirmé.
Le principal verrouillé dépensé par `agent_transfer`, par les remboursements, par la pénalité de R12.1d et par toute autre jambe
extérieure au `payable` **NE DOIT PAS** produire de crédit. Le montant débloqué d'une attribution Agent est `⌊K/3⌋`, où
`K` est le total de la partie verrouillée de ses `payable` crédités. Sa dépense de calcul verrouillée `C`, c'est-à-dire le principal prélevé par les appels
de calcul de R8.8, net des remboursements rendus à l'attribution, **NE DOIT PAS** dépasser `⌊3P/4⌋`, où `P` est son
principal à la création : la dépense ne peut donc pas consommer le quart que son crédit débloque ; le principal
ni dépensé ni débloqué **DOIT** rester gelé.

<small>Morceau 067 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R8.8 — Réclamation et dépense verrouillée.** `claim_vested` **DOIT** utiliser la tête finalisée pour calculer le
montant débloqué, en soustraire le montant déjà réclamé, et ne libérer du gel de l'attribution qu'un reste
positif. Le principal encore verrouillé d'une attribution Agent **PEUT** être dépensé uniquement par
`agent_transfer`, `open_channel`, `top_up_escrow` et `force_open`, pour du calcul, dans la limite du plafond de dépense
de R8.7 ; cette dépense **DOIT** consommer du principal en cours d'acquisition et **NE DOIT PAS** le transformer en crédit librement
transférable. Le séquestre qu'un canal prélève sur le principal verrouillé, à l'ouverture ou par complément, est sa
partie verrouillée. À la clôture, le séquestre **DOIT** être réparti une seule fois, dans cet ordre : le `payable` est imputé
d'abord sur la partie verrouillée ; un remboursement est ensuite imputé d'abord sur ce qui reste de la partie verrouillée et rend
cette part à l'attribution sous forme de principal gelé, ce qui réduit sa dépense de calcul verrouillée ; toute autre jambe
est imputée sur le reste. Le principal encore
verrouillé d'une attribution Miner **PEUT** être engagé comme mise en jeu propre de ce mineur (§6.1), et le principal encore
verrouillé d'une attribution Validator **PEUT** être engagé comme mise en jeu propre de ce validateur (§15.2) ; dans les deux
cas, il reste gelé
tant qu'il est engagé, puis après la sortie de mise en jeu, jusqu'à son déblocage. Le principal encore verrouillé d'une attribution Miner ou
Validator **NE DOIT PAS** être autrement dépensé, transféré ni utilisé pour du calcul ; la confiscation de la mise en jeu engagée
s'y applique. Comme les gels de mise en jeu et d'attribution se recouvrent, une confiscation de la mise en jeu engagée d'un bénéficiaire **DOIT**
être imputée d'abord sur le principal encore gelé de l'attribution, à hauteur du plus petit des deux montants, la confiscation ou ce
principal, et seul le reste sur un autre solde. La partie imputée sur l'attribution **DOIT** être ajoutée à `S`
et retirée du gel de l'attribution de façon atomique avec la confiscation, afin que celle-ci n'échoue jamais à cause du gel de
l'attribution.

<small>Morceau 068 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

##### Structures de données

Une attribution d'airdrop enregistre son niveau, son principal à la création, son bloc de départ et le montant réclamé. Une attribution Miner
ou Validator enregistre aussi le total du principal `S` qui lui a été confisqué (et une attribution Miner, son
crédit de déblocage accumulé), une attribution Agent
sa dépense de calcul verrouillée et son crédit de dépense accumulé, et un canal la partie verrouillée de son séquestre. L'instantané
de conversion enregistre la hauteur ratifiée de l'ère T, la cohorte et l'activité des comptes, les filtres de fraude et de
grappe, l'allocation et une empreinte qui les lie.

Le score de conversion, la base d'activité des validateurs, l'ordre de libération des attributions Validator et le sort de la réserve
restent ouverts dans E.38.

#### Justification et sources (non normatif)

Fondements : ghost-task-sampling-design.md (échantillonnage,
`GhostTaskCommitment`/`MinerExecutionEvidence`/`CheckerVerdict`, séparation émetteur / contrôleur + appel),
miner-capacity-stake-calibration.md.
Allocation de genèse et acquisition progressive : plan de passage de l'ère T à l'ère 0,
SPEC-022 (la courbe linéaire du pallet,
modulée par la performance, remplacée par D-0517 pour les attributions Miner et Validator),
dépense de calcul verrouillée ; provenance : D-0421 (allocation fondée d'abord sur le
travail), D-0438 et D-0440 (pools de cohorte actuels), D-0514 (offre de conversion, éligibilité et
entrées du score, instantané, et l'ajustement des mineurs à échec fermé), D-0547 (durée de saison de l'ère T
configurable, avec des pools de conversion fixes ; modifie la fenêtre d'instantané de D-0514), D-0517 (le quart des mineurs à la genèse
et le crédit de déblocage gagné par le travail, le gel des validateurs jusqu'à la première division par deux puis la libération quotidienne — remplacés par le déblocage linéaire dès la genèse de D-0539 — et l'immobilité du
principal verrouillé des mineurs et des validateurs ; elle remplace l'ajustement des mineurs de D-0514 et restreint la dépense
verrouillée de D-0515 aux attributions Agent), D-0527 (crédit de déblocage des mineurs pour les récompenses de bloc de la jambe des mineurs
émises au profit du bénéficiaire, en plus de ses paiements réglés ; remplace le point 1 de D-0517), D-0515 (arrivée des attributions, réclamations et
dépense de calcul verrouillée), D-0522 (déblocage des agents par la dépense : un FLOP pour trois de principal verrouillé dans un
`payable` réglé, le plafond de dépense des trois quarts, et l'imputation des paiements et des remboursements d'abord sur la partie verrouillée). Formel, pour la seule attribution à acquisition par le travail de R8.1 :
`FlopSpecs/Vesting.lean` (`unlock_le_ratio`, dont
l'hypothèse `h1 : R_p ≤ 1` est assurée par l'écrêtage de R8.1). La sous-déclaration à la calibration par un `B_p` bas reste
le **[GAP]** de M13. État :
annexe H.

<small>Morceau 069 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### 9. Émission et offre

| Paramètre | Valeur |
| --- | --- |
| Offre totale de genèse | genesis_supply = 4 400 000 000 FLOP (pas de préémission pour des investisseurs, pas d'enchère) — trois airdrops : genesis_miner_airdrop = 1 200 000 000 · genesis_validator_airdrop = 1 200 000 000 · genesis_agent_airdrop = 1 200 000 000 ; plus le reliquat genesis_reserve = 800 000 000 (écosystème et incitations — il finance le classement de parrainage hors chaîne de l'explorateur, des loteries de parrainage périodiques, des programmes pour les développeurs et les récompenses de divulgation de failles de sécurité ; ce n'est pas un airdrop) |
| Récompense de bloc de l'ère 0 | initial_block_reward = 96 FLOP/bloc (paramètre fixe par bloc ; divisé par deux selon le calendrier ; pas de plafond) |
| Répartition | miner_share_ppt = 75 % aux mineurs · validator_share_ppt = 10 % aux validateurs · agent_share_ppt = 10 % aux agents · staker_share_ppt = 5 % aux participants à la mise en jeu (ère 0 : 72 · 9,6 · 9,6 · 4,8 FLOP/bloc) |
| Part des validateurs | pool des validateurs de 10 %, à parts égales par siège actif, sans prime de comité (§9.1 R9.5) ; validator_reward_bond_ppt = 500 ppt : 50 % de chaque part engagés et verrouillés, 50 % liquides à l'émission, toutes les jambes de frais liquides (§9.1 R9.13) |
| Jambes des agents et de la mise en jeu | jambe des agents de 10 % + pool communautaire de mise en jeu de 5 %, verrouillé dans la durée (7 niveaux de durée de verrouillage, aucun risque de confiscation ; pas de délégation à un opérateur), émis au profit de comptes de pool souverains dérivés par le protocole ; mécanique de versement en aval dans E.40 |
| Subvention Labs/Foundation | émission distincte de subsidy_per_block_per_recipient = 8 + 8 FLOP/bloc (flop-subsidy), divisée par deux avec la récompense sur les 5 ères de subvention (subsidy_duration_blocks = 315 360 000, ~10 ans) ; 1 955 231 984 FLOP au total (blocs 1..=315 359 999, le bloc 0 n'étant pas récompensé selon R9.7) |
| Première division par deux | bloc 63 072 000 (jour 730) → 48 FLOP/bloc |
| Plancher perpétuel | floor_reward = 3 FLOP/bloc à partir de l'ère 5 (bloc 315 360 000, jour 3650), pour toujours |

<small>Morceau 070 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 9.1 Exigences

- **R9.1 — Source de la récompense de bloc.** La récompense par bloc **DOIT** provenir de
`params/flop-protocol-params.yaml` (`initial_block_reward`, reflété dans
`RewardInitialPerBlock`), et **non** être codée en dur ni définie par seconde. Elle suit le calendrier fixe de division par deux et n'est
**pas** soumise à un plafond d'émission de gouvernance qui lui serait supérieur — la récompense de genèse *est* la borne
(`emission ≤ 96`).

- **R9.2 — Division par deux.** L'émission **DOIT** être divisée par deux, géométriquement, aux frontières d'ère indexées par bloc
`era(b) = ⌊b / H⌋` (`H` = `halving_interval_blocks` = 63 072 000),
avec un plancher : `96 → 48 → 24 → 12 → 6 → 3` après `max_halvings` = 5, puis
`floor_reward` = 3 FLOP/bloc pour toujours. Une période de distribution `(last, now]`
à cheval sur une frontière d'ère **DOIT** valoriser chaque bloc produit `b ∈ (last, now]` au taux de `era(b)`.
Comme le bloc de genèse `0` n'est pas récompensé (R9.7), l'ère `0` compte `H − 1` = 63 071 999 blocs récompensés
(`1..=63,071,999`) et chaque ère `e ≥ 1` compte `H` = 63 072 000 blocs récompensés
(`e·H..=(e+1)·H − 1`). Les récompenses de bloc sont liquides à l'émission
(R9.13) ; les attributions d'airdrop se débloquent selon le §8.2, R8.7. L'émission cumulée sur la phase de division par deux (fin de
l'ère 5, bloc `378,431,999`, ~année 12) est `R₀·H·63/32 − R₀` = 11 920 607 904 FLOP (`2·R₀·H·63/64 = 11,920,608,000` dans la forme close à `H` blocs par ère, avant de retrancher le bloc 0 non récompensé) ; elle atteint
`2·R₀·H − R₀` = 12 109 823 904 FLOP (`2·R₀·H = 12,109,824,000` avant de retrancher le bloc 0) à la fin de
l'ère 6 (bloc `441,503,999`, ~année 14) — **ce n'est pas un plafond strict** ; le plancher perpétuel ajoute ensuite
`floor_annual_emission` = 94 608 000 FLOP/an pour toujours.

<small>Morceau 071 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R9.3 — Subvention.** La subvention Labs/Foundation **DOIT** être une émission distincte (`flop-subsidy`), qui s'ajoute
à la récompense de bloc et n'en fait jamais partie. FLOP Labs et la FLOP Foundation **DOIVENT** recevoir chacune
`subsidy_per_block_per_recipient` = 8 FLOP/bloc à l'ère de division
par deux 0, et ce taux **DOIT** être divisé par deux aux mêmes frontières de 63 072 000 blocs que la récompense de bloc
(`era(b) = ⌊b / H⌋` : 8 → 4 → 2 → 1 → 0,5 par bénéficiaire) et valoir exactement **0 à partir de l'ère 5** — la subvention PREND FIN à la
frontière même où la récompense ATTEINT SON PLANCHER (`b = 315,360,000`). Les 0,5 FLOP de l'ère 4 sont fractionnaires en FLOP mais exacts en unités
de base (5 × 10¹⁷), et l'implémentation **NE DOIT PAS** les tronquer. Le bloc d'extinction, exclu, est
`subsidy_duration_blocks` = 315 360 000 (`5·H`, ~10 ans) ; le
bloc de genèse `0` n'étant pas récompensé (R9.7), la subvention est émise sur `315,359,999` blocs produits (`63,071,999` à
l'ère 0 et `63,072,000` à chacune des ères 1–4), si bien que le total émis =
`63,072,000 × (16 + 8 + 4 + 2 + 1) − 16` = 1 955 231 984 FLOP (`1,955,232,000` dans la forme close à `H` blocs
par ère, avant de retrancher le bloc 0 non récompensé).

- **R9.4 — Genèse.** La genèse est fondée d'abord sur le travail (pas de préémission pour des investisseurs, pas d'enchère, pas d'allocation à l'équipe).
`genesis_supply` = 4 400 000 000 FLOP **DOIT** être allouée à exactement quatre
enveloppes de genèse et à rien d'autre : les trois airdrops —
`genesis_miner_airdrop`,
`genesis_validator_airdrop`,
`genesis_agent_airdrop` (3 600 000 000 FLOP ensemble, 1 200 000 000
chacun) — plus la réserve d'écosystème `genesis_reserve` = 800 000 000 FLOP,
qui est une allocation de genèse mais **pas** un airdrop (affectée aux versements du classement de parrainage hors chaîne de l'explorateur, à des loteries de parrainage périodiques, à des programmes pour les développeurs et aux récompenses de divulgation de failles de sécurité, en remplacement des commissions de parrainage en chaîne). La somme des quatre **DOIT** être exactement égale à
`genesis_supply`. La cohorte des validateurs est par définition la caution agrégée —
`validator_min_stake` ×
`validator_active_set_cap` — si bien que, lors du choix des paramètres
de genèse, une modification du plancher de caution déplace cette cohorte et donc `genesis_supply` (D-0440).

<small>Morceau 072 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R9.5 — Répartition du pool des validateurs.** Le pool des validateurs de 10 % de la récompense de bloc
(`validator_share_ppt` = 100 ppt) **NE DOIT PAS** être augmenté par une
surtaxe d'émission ni par une seconde émission. (La part distincte de 15 % des validateurs sur les frais d'inférence est une jambe de frais de
règlement d'extrinsèque, non une émission ni une dilution des récompenses de bloc ; voir l'annexe D.)
Il **DOIT** être réparti à parts égales entre les sièges actifs, sans pondération par la mise en jeu et sans prime
de comité (la mise en jeu au-dessus du plancher n'influe que sur la sélection des sièges selon R15.5, jamais sur la part de récompense), la poussière entière étant attribuée de façon déterministe pour que la somme des versements soit exactement égale au pool. Un siège
dont la fenêtre de SLA échoue perd la part de cette fenêtre (R15.5c ; la destination des sommes perdues relève de E.59). La
jambe des validateurs sur les frais d'inférence (R12.1a) **DOIT** utiliser la même allocation égale par siège. Pour les canaux du
profil 1 de D-0545, des crédits fractionnaires cumulés remplacent l'arrondi entier à chaque attribution ; les restes
partagés sont réservés aux frontières de composition ou d'adossement, jamais attribués aux nouveaux venus.
Cela vaut sans changement sous
la répartition en quatre : les jambes des agents et de la mise en jeu sont prélevées **sur le reliquat des mineurs**
(`miner_share_ppt` 900 → 750 ppt), jamais ajoutées par-dessus, si bien que
`validator_share_ppt` reste à 100 ppt.

- **R9.6 — Répartition des frais de transaction.** L'acheminement des frais à l'échelle du protocole **DOIT** fonctionner sans aucun brûlage :
`tx_fee_burn_percent_live` = 0 % de brûlage (`BurnFees`), l'auteur du
bloc recevant `tx_fee_author_share_percent_live` = 100 %
des frais d'inclusion de la transaction (frais de base + de longueur encodée + de poids ajusté) et 100 % des pourboires.
Les frais de règlement d'inférence portent de même un brûlage de 0 % (répartition 85 % mineur / 15 % validateurs selon le §12.1, R12.1a).
Taxonomie complète : annexe D.

- **R9.12 — Jambes des agents et de la mise en jeu.** Les jambes `agent_share_ppt` = 100 ppt et
`staker_share_ppt` = 50 ppt **DOIVENT** être émises à chaque période de
distribution au profit de deux comptes de pool souverains dérivés par le protocole (`PalletId`, forme du §9.3, R9.10), un par jambe.
La jambe `staker_share_ppt` = 50 ppt (5 %) finance le pool communautaire
de mise en jeu verrouillé dans la durée, sur sept niveaux de durée de verrouillage, sans risque de confiscation et sans intermédiaire validateur ni
mineur. La distribution en aval depuis l'un ou l'autre pool **NE DOIT PAS** avoir lieu tant que sa politique de
distribution n'est pas ratifiée (E.40) ; les pools s'accumulent et l'émission
donne lieu à un événement. Les deux jambes **DOIVENT** être prélevées sur la part des mineurs, de sorte que la somme des quatre jambes soit de 1 000 ppt,
le pool des validateurs restant inchangé (§9.1 R9.5).

<small>Morceau 073 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R9.13 — Liquidité des récompenses.** La jambe des mineurs de chaque récompense de bloc et la subvention Labs/Foundation
**DOIVENT** être liquides à l'émission : le protocole **NE DOIT PAS** les capitaliser automatiquement en mise en jeu, les mettre en jeu d'office,
les soumettre à une acquisition progressive, ni les verrouiller d'une autre façon. Sur la part de la jambe des validateurs qui revient à chaque siège actif,
`validator_reward_bond_ppt` **DOIT** être ajouté à la mise en jeu propre engagée
de ce siège et à son verrou (R15.7a), et se débloque linéairement sur
`validator_unlock_duration_blocks` à partir de son engagement ; le
reste de la jambe des validateurs, et toute jambe de frais des validateurs, **DOIVENT** être liquides à l'émission. À 500 ppt,
cela donne 50 % engagés et verrouillés et 50 % liquides ; débloquer une tranche **NE DOIT PAS** la faire sortir de la mise en jeu. Comme chaque
tranche engagée se débloque à partir de son propre engagement, un validateur qui garde son siège sans interruption détient, par conception, un solde
verrouillé glissant.
Les frais d'inférence du profil 1 de D-0545 réalisent la liquidité sous forme de crédits entièrement financés et immédiatement
réclamables : les crédits gagnés et les fractions de bénéficiaire n'expirent jamais, aucun verrou de mise en jeu ne s'applique,
et le demandeur paie les frais de transaction normaux du retrait. Les conditions des canaux existants restent
inchangées. La jambe des agents s'accumule dans son pool souverain
selon R9.12, et cette accumulation n'est pas un verrou ; une fois sa politique de distribution ratifiée
(E.40), tout versement de la jambe des agents **DOIT** être liquide au paiement.
Engager un solde liquide comme mise en jeu reste le choix de son détenteur. La liquidité de la jambe de la mise en jeu relève toujours de
E.40.

- **R9.14 — Versement paginé aux mineurs.** La jambe des mineurs d'une période de distribution **DOIT** être payée à partir d'un instantané
gelé à la clôture de la période : la fenêtre de la période, sa jambe des mineurs et son total de `G_n` crédités.
Chaque mineur crédité **DOIT** recevoir `⌊miner_leg · G_n(miner) / total⌋` de cet instantané, une fois au
plus, quel que soit le bloc qui le paie. Les crédits enregistrés après la clôture **DOIVENT** ne compter que pour une période
ultérieure. Le versement **PEUT** s'étaler sur `⌈n / P⌉` blocs après la clôture, où `n` est le nombre de mineurs
crédités de la période et `P` le nombre de mineurs que peut contenir la part de versement d'un bloc
(`reward_payout_block_share_percent` du bloc) ;
le nombre de mineurs par période **NE DOIT PAS** être plafonné. Tant qu'une période est encore en cours de paiement, la
clôture suivante **DOIT** attendre, et sa fenêtre court alors de la clôture précédente jusqu'au bloc où elle a
lieu, de sorte que chaque bloc produit est valorisé une seule fois (R9.1, R9.2). L'ordre de paiement **NE DOIT**
changer aucun montant et **DOIT** partir d'un point différent de l'ordre à chaque période (D-0558).

<small>Morceau 074 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 9.2 Gouverneur de survie (désactivé par défaut, armé par la gouvernance)

Un gouverneur de l'offre, dépendant de l'état, **PEUT** être armé par la gouvernance pour amortir la spirale d'exode, uniquement à l'approche des
seuils d'effondrement (`governor_default_enabled` = false) : un
**amortissement de l'émission indexé sur l'utilisation** (relever la récompense des mineurs quand l'utilisation est basse ; indexé sur
l'utilisation, **jamais sur le prix** — anti-Terra ;
`governor_emission_damping_util_floor` /
`governor_emission_damping_max_boost`) et un **calendrier de brûlage
dynamique** (10→15→25 % selon l'ère : `governor_dynamic_burn_tier1` …
`tier3`). La falaise de revenu des participants au jour 730 (mineurs 72 → 36,
validateurs 9,6 → 4,8 FLOP/bloc) est le premier cas de tension ; l'émission totale par bloc y baisse d'exactement
la moitié (112 → 56), parce que la subvention est divisée par deux en même temps que la récompense au lieu de s'éteindre. La
marche la plus profonde de l'émission totale est désormais au jour 3650 (ère 5), où la récompense atteint son plancher perpétuel et où
la subvention prend fin purement et simplement : 7 → 3 FLOP/bloc, soit une baisse de 4/7 ≈ 57,1 %.

**Récompenses couplées à la demande (invariant).** La PoI **DOIT** ne payer que le travail accompagné d'un enregistrement de demande
autorisé par le payeur, des preuves de vérification applicables et d'un règlement, ou bien le plancher d'amorçage par tâches
synthétiques, explicitement borné. Un enregistrement autorisé par le payeur prouve une demande au sens du protocole ; il ne prouve pas l'existence d'un
client économiquement indépendant. Un payeur contrôlé par un mineur peut acheter de l'inférence véritable et recycler une grande
partie du paiement tout en visant les récompenses de travail. La rentabilité de l'opération dépend du calcul irrécupérable,
des frais, du capital, des coûts d'audit, des barèmes de récompense et de remise, et de la propriété au sein de la coalition ; le modèle de demande externe et de
demande fictive est E.49.

<small>Morceau 075 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 9.3 Configuration de genèse

Les éléments essentiels de la genèse qui sont critiques pour le consensus (le guide opérationnel de déploiement —
`GENESIS_AND_DESUDO_RUNBOOK` — reste séparé).

- **R9.7 — Offre à la genèse.** L'offre totale de genèse **DOIT** être
`genesis_supply` = 4 400 000 000 FLOP (18 décimales), détenue à la genèse **uniquement**
par les trois cohortes d'airdrop et la réserve d'écosystème du §9.1, R9.4 — pas de préémission pour des investisseurs, pas d'enchère, pas
d'allocation à l'équipe. Aucune récompense de bloc n'a été émise à la genèse ; l'émission de l'ère 0 commence avec la production
de blocs.

- **R9.8 — Constantes de la spécification de chaîne.** Fixées à la genèse et visibles du consensus : **18 décimales** (unité
de base 10⁻¹⁸ FLOP) ; le symbole présenté aux utilisateurs, via `TOKEN_SYMBOL` (une étape d'image de marque du mainnet, §14.2) ; le
**préfixe SS58** `SS58Prefix` = 42, le préfixe générique de Substrate, identique sur tous les réseaux FLOP (§6.5) ;
temps de bloc de 1 s ; dépôt existentiel de 0,01 FLOP.

- **R9.9 — Autorités initiales.** La spécification de chaîne de genèse **DOIT** amorcer l'ensemble initial de validateurs et ses
clés de session (BABE + AlephBFT), ce qui met en route le comité de finalité du §2. Après la genèse, `ActiveValidators`
n'admet des validateurs **que** par la resélection par session du §15 (R15.5) et par le rétablissement, via `un_jail` /
`rejoin`, de validateurs mis à l'écart ou exclus pour indisponibilité prolongée, dans la limite de
`validator_active_set_cap` (§15.5, §15.7).

- **R9.10 — Comptes souverains du protocole.** Les comptes de la **FLOP Foundation** et de **FLOP Labs** sont
dérivés par le protocole (comptes souverains `PalletId` ; le mainnet **DEVRAIT** lier chacun à une multisignature). Ce sont
les bénéficiaires et destinations, définis à la genèse, de la subvention Labs/Foundation (§9.1, R9.3), de 100 % du produit
des confiscations sur tous les chemins de faute (§11.3, sans brûlage) et de la pénalité de session en échec `φ` (§12.1d) — jamais
un revenu de mineur.

- **R9.11 — Origine d'amorçage et retrait de sudo (à sens unique).** À la genèse, Root est détenu par `pallet_sudo` (§14.1,
index 50) — une clé de développement publique sur le devnet, une multisignature sur le mainnet. La gouvernance n'est **pas** la seule autorité
Root tant que la **passation de retrait de sudo** n'a pas neutralisé et supprimé `pallet_sudo` et acheminé `RawOrigin::Root`
vers la piste `protocol_upgrade` (§14.1). Le runtime de production **NE DOIT PAS** exposer de clé Sudo ni de
chemin Root hors gouvernance après la passation. Un `set_code` arbitraire approuvé par la gouvernance peut remplacer ces
gardes ; l'affirmation est donc limitée au code de runtime approuvé (§14.1, E.50).

<small>Morceau 076 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### Justification et sources (non normatif)

Provenance : `D-0558` (jambe des mineurs payée par pages dans `on_poll` à partir d'un instantané gelé, sans plafond du nombre de mineurs, R9.14), `D-0513` (préfixe SS58 42 sur tous les réseaux, R9.8), `D-0440` (caution de validateur 305 505 → 1 200 000, ce qui porte la cohorte des validateurs de
305 505 000 → 1 200 000 000 et le pool de 3 500 000 000 → 4 400 000 000 ; remplace le pool de D-0438 et
la caution de D-0435, ne touche pas à l'émission), `D-0438` (pool de genèse 2 483 460 000 → 3 500 000 000, avec
un nouveau découpage des quatre cohortes ; remplace les tailles de pool de D-0421/D-0435, ne touche pas à l'émission), `D-0436` (cinq divisions par deux, plancher de 3 FLOP,
subvention sur 5 ères — remplace la clause de sixième division par deux
de D-0421 et modifie le calendrier de subvention de D-0435), `D-0435` (répartition en quatre, subvention divisée par deux), `D-0421`
(genèse fondée d'abord sur le travail),
`D-0408` (répartition des validateurs), `D-0410` (gouverneur de survie), `D-0529` (aucun brûlage à l'échelle du protocole : 0 % de brûlage des frais
de transaction, 0 % de brûlage des frais d'inférence, 100 % des confiscations à `FLOPFoundationAccount`, en remplacement du brûlage provisoire de 10 %
et de la cible 80/10/10), `D-0530` (mise en jeu propre de l'opérateur uniquement ; pool communautaire de mise en jeu de 5 %, verrouillé dans la durée,
sur 7 niveaux), `D-0531` (classement de parrainage hors chaîne de l'explorateur et loteries de parrainage périodiques,
financés par `genesis_reserve`, en remplacement des commissions de parrainage en chaîne de 6–10 % du classeur). Amorçage à l'équilibre (le seigneuriage du jeton subventionnant de l'inférence utile en dessous du coût du calcul —
le régime Duplexia) : Pass et al., *Economics of PoUW*, arXiv:2606.06700, le surcoût de duplex de FLOP,
`δ ≈ low single-digit %` (quelques pour cent, sous la référence de ~10 % du cuPOW de Pearl, arXiv:2606.04819), étant vérifié par machine sous le nom
`Duplexia.subsidy_below_cost`. Fondements :
halving-exodus-boundary-conditions.md,
fee-design.md, miner-validator-economics.md,
agent-token-economics.md,
f2-exodus-threat-model.md,
pouw-landscape-2026.md,
gonka-cocoon-deep-dive.md,
demand-bound-useful-work-certificates.md. Preuves de revue sur le risque de demande et de valeur :
prepublication-evidence.md. Les affirmations sur la subvention et sur l'économie des participants
restent conditionnées aux entrées de demande externe, de distribution, de valeur de la garantie et d'exposition simultanée
de E.8, E.35, E.38–E.40 et E.49. Précision de provenance : `D-0501`. Modèle complet :
Tokenomics Specification. Formel :
`reference_tokenomics_supply.qnt`,
`FlopSpecs.lean`,
`FlopSpecs/HalvingBoundary.lean`. État :
annexe H.

<small>Morceau 077 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### 10. Échange atomique HTLC

`has-station` implémente `create/redeem/refund_htlc` et `create_cross_chain_htlc`.

#### 10.1 Exigences

- **R10.1 — Atomicité locale et conservation.** Chaque verrou de hachage `H = SHA256(s)` de la jambe FLOP **DOIT** permettre au
plus une des deux opérations, encaissement ou remboursement, conserver les fonds verrouillés et interdire la double réclamation. Le
`htlc_burn_share_ppt` livré vaut zéro ; avec ce réglage, la résolution par expiration préserve
la totalité du principal verrouillé. L'aboutissement de bout en bout entre chaînes
est conditionné aux hypothèses de finalité, d'inclusion, de préimage, d'expiration, d'identité, de frais
et de relais de la paire désignée, aux §10.2–§10.3 ; ce n'est pas une garantie d'atomicité inconditionnelle.

- **R10.2 — Symétrie des verrous temporels.** Après conversion de la durée étrangère en blocs FLOP d'une seconde,
`T_FLOP` **DOIT** satisfaire
`T_FLOP ≥ T_other + max(ceil(T_other × p / 100), max_finality_stall + current_finality_lag)`,
où `p` est
`htlc_timelock_symmetry_safety_margin_percent`,
`max_finality_stall` est `max_finality_stall`, et
`current_finality_lag` est le nombre de blocs dont le bloc qui évalue l'admission devance le
préfixe finalisé (`FinalizedPrefix`, R2.2), c'est-à-dire `block_number − finalized_number` lu dans ce
bloc. `create_cross_chain_htlc` et le `create_htlc_commit` entre chaînes **DOIVENT** appliquer la porte d'ouverture liée à la
finalité avant d'évaluer cette relation : si `current_finality_lag` est supérieur ou égal à
`finality_freeze_threshold`, l'ouverture est rejetée. Cette
relation n'est donc évaluée que pour un retard inférieur à ce seuil. La relation est évaluée à l'admission, et
l'égalité est admise : un `T_FLOP` exactement égal au membre de droite est accepté. Cette marge est une
condition nécessaire d'admission, non une garantie d'inclusion à temps à elle seule.

- **R10.3 — Remboursement à l'épreuve des réorganisations.** Un remboursement **DOIT** être conditionné à la tête **finalisée** par AlephBFT, non à la
tête de chaîne (un remboursement conditionné à la tête de chaîne n'est pas sûr face aux réorganisations).

- **R10.4 — Confiance dans le relais.** `relay_preimage` **DOIT** être soumis à permission (liste d'autorisation gérée par root,
`register_relayer` / `RegisteredRelayers`) : un relais ne fait que libérer à son propre profit un HTLC déjà verrouillé,
sur présentation d'une préimage valide. Les déploiements supposent en outre
que ce compte autorisé est bien la contrepartie voulue, parce que le destinataire d'un ordre n'est pas lié dans
l'appel au runtime.

- **R10.5 — Règlement sur plusieurs blocs.** Une génération longue **DOIT** verrouiller un `G_n` maximal estimé et régler
le montant réel à l'encaissement, d'après le nombre de jetons attesté ; l'expiration rembourse automatiquement.

L'implémentation dormante d'un brûlage non nul à l'expiration est une proposition (D-0523), en attente de ratification
et d'une mise à niveau distincte du runtime. Ce n'est ni une règle économique activée ni une garantie de plancher de frais.

<small>Morceau 078 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 10.2 Qualification des paires de chaînes

La machine à états de la jambe FLOP et chaque composant de la chaîne de contrepartie sont distincts. L'aboutissement au niveau de la paire dépend
de choix non résolus sur le sens, la liaison de la chaîne, de l'actif et des participants, la finalité et l'observation par jambe,
l'orientation et les marges des expirations, la reprise et l'inclusion des transactions. E.48 suit ces choix et les
preuves nécessaires pour qualifier une paire désignée ; l'annexe H consigne l'état de l'implémentation.

À la publication initiale, l'affirmation pour FLOP/BTC natif, FLOP/NEAR natif et FLOP/NEP-141 sur NEAR est
**une simple cible**, dans le sens révélation sur la chaîne de contrepartie → relais sur FLOP. Une expiration permet le remboursement ; elle
n'éteint pas à elle seule une créance sur le verrou de hachage. Les cibles d'aboutissement et de remboursement dépendent donc de
l'inclusion sur les deux chaînes et de l'ordre des transitions terminales, y compris le remboursement côté contrepartie avant une réclamation tardive.
Aucune garantie d'aboutissement n'est affirmée pour une paire de chaînes déployée.

#### 10.3 Robustesse des incitations

Le HTLC simple est peu coûteux à attaquer (MAD-HTLC) : une contrepartie rationnelle peut soudoyer des auteurs de blocs qui maximisent leurs frais
pour qu'ils retiennent un encaissement ou un remboursement honnête jusqu'à ce que le verrou temporel bascule. Un remboursement sur préfixe finalisé supprime un risque local
de réorganisation ; il ne garantit pas qu'un encaissement soit inclus avant son échéance. Le contrat
local prouve qu'au plus une transition d'encaissement ou de remboursement réussit dans sa machine à états. L'atomicité entre
chaînes suppose en outre la finalité par jambe, l'inclusion à temps, la bonne orientation des expirations, la disponibilité
de la préimage et la reprise par le relais. Le théorème de dissuasion par plancher de frais est conditionné à des frais honnêtes au
moins égaux à la valeur que la coalition peut encore extraire. La conception des frais et de l'inclusion nécessaire pour satisfaire
cette prémisse reste ouverte dans E.48.

<small>Morceau 079 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### Justification et sources (non normatif)

Antériorités : MAD-HTLC (arXiv:2006.12031), He-HTLC (ePrint 2022/546), qui *brûle* une part du chemin
de collusion. Provenance : correspondance HTLC entre le modèle formel et le pallet dans
formal-to-implementation-bridge.md ; affirmation de confiance
`htlc.counter_chain_bribery_residual` dans `trust-manifest.toml` ;
options de pont `docs/bridge/settlement.md`. Hypothèses de revue :
prepublication-evidence.md. Précision de provenance : `D-0501`.
Preuves internes de qualification : preuves HTLC par paire de chaînes.
Formel :
`FlopSpecs/Temporal.lean` (`htlc_atomic`,
`refund_within_tlock`), `FlopSpecs/HtlcIncentives.lean`
(`collusion_deterred`, `no_burn_floor`),
`FlopSpecs/HtlcRefundFinality.lean`
(`refund_final_safe`), `reference_htlc_atomic_swap.qnt`. État :
annexe H.

### 11. Invariants de sécurité

Des modèles Quint/TLA+, sous `../formal-specs/`, décrivent des versions des invariants ci-dessous.
Les invariants sont normatifs. Un résultat de vérification de modèle vaut pour le modèle énoncé, ses hypothèses, les bornes
explorées et l'exécution de l'outil ; un fichier de modèle ne prouve pas à lui seul toute exécution de l'implémentation. L'index
d'attribution et l'annexe H séparent ces artefacts de l'application par le runtime et des obligations de conformité ouvertes.

#### 11.1 Invariants appliqués

| Invariant | Règle (normative) | Application |
| --- | --- | --- |
| INV-02 / plafond de session | la dépense d'une session DOIT être ≤ au plafond de session | agent_transfer contrôle remaining_session_cap() (SessionCapExceeded) |
| autorité de fail_task | seul un rapporteur autorisé, limité en fréquence, DOIT pouvoir faire échouer une tâche | aucune : le chemin par tâche et son appel fail_task ont été supprimés (annexe H.5), si bien que cette règle ne lie aucun appel actuel |
| INV-S01 / nonce de session | un nonce de session DOIT être monotone (contre le rejeu) | SessionInfo.nonce validé + incrémenté à chaque usage (InvalidSessionNonce) |
| INV-M06 / atomicité du versement | un versement de règlement DOIT être tout ou rien : les jambes du mineur et des validateurs, le remboursement de l'agent et le transfert φ·(E−P) à FLOPFoundationAccount (R12.1d) aboutissent tous ou aucun | payout_settlement de compute-channel : un transfert au mineur, un remboursement de l'agent ou une jambe de pénalité en échec annule l'extrinsèque de règlement, si bien qu'aucune jambe n'aboutit sans les autres (destination de la jambe de pénalité : annexe H.5) |
| Offre | le plafond d'émission + la monotonie de la division par deux DOIVENT tenir | reference_tokenomics_supply.qnt |
| HTLC | conservation locale + aboutissement conditionnel + symétrie des verrous temporels (§10) | reference_htlc_atomic_swap.qnt |
| Canal | la conservation + l'absence de double règlement DOIVENT tenir | reference_channel_settlement.qnt |
| DA | récupérabilité + « servir ou être confisqué » (§5.3) | reference_da_retrievability.qnt |

<small>Morceau 080 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 11.2 Porte de règlement `G_n` des sessions

- **R11.2.** Les appels `settle` / `force_settle` d'un canal **DOIVENT** appeler `GnSink::validate_session_gn` avant tout versement
ou crédit : un `G_n` agrégé non nul **DOIT** tenir dans le domaine de crédit, le plafond d'efficacité du mineur, le
plafond de calibration finalisé, la caution de capacité du §6.1 et le garde-fou de débit qui ne fait que rejeter (§4.1).

- **R11.2a.** C'est une **borne de vraisemblance, non une validation de l'exécution.** `settle` **DOIT** vérifier la signature
et le chemin de Merkle de chaque `VerifiedTurn` soumis par rapport à une seule `final_root`, rejeter les indices de tour en double ou
hors plage, faire la somme contrôlée des valeurs `g_n` soumises, et exiger que cette somme soit égale à
`aggregate_gn` (`verified_work_from_turns` ; §12.1). Cela authentifie les valeurs des feuilles soumises et
leur arithmétique. Cela ne prouve pas que l'exécution déclarée a eu lieu, ni que les tours soumis
épuisent une transcription engagée de façon indépendante (E.43/E.44).

- **R11.2b.** Le versement d'un canal du profil actuel **NE DOIT PAS** émettre de crédit de travail public, augmenter les accumulateurs
de récompense ni le travail d'acquisition conditionnée à la performance, rafraîchir la récence au comité, ni mettre à jour la calibration à partir d'un
reçu. Cela vaut pour les versements coopératifs, par certificat, unilatéraux, à terme et en cas de DA irrécupérable.
L'expiration de la contestation **NE DOIT PAS** suffire à rendre un reçu éligible au crédit de travail public. (Le crédit de déblocage Miner et le
crédit de dépense Agent, privés et libellés en paiements, sur les attributions d'airdrop de l'ère 0 selon le §8.2, R8.7,
ne sont ni du crédit de travail public, ni une accumulation de récompense de bloc, ni du `work-vesting` (`R_p²`), et ils s'acquièrent après
la finalité, plus `channel_dispute_window_blocks`, comme le régit
R8.7.) Un futur crédit de travail public audité de façon indépendante
et la récupération du crédit historique exigent les preuves distinctes et la décision de protocole de E.44.

<small>Morceau 081 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 11.3 Table de confiscation des validateurs

`pallet_validators` est l'unique autorité pour les pénalités des validateurs.

| Faute | Pénalité | Effet | Retour |
| --- | --- | --- | --- |
| Collusion (signature d'une fausse preuve de G_n) | slash_fraud_percent = confiscation de 100 % (à la Foundation) | exclusion + liste noire | aucun |
| Équivoque (blocs BABE contradictoires, bifurcations d'unités AlephBFT ou justifications de finalité contradictoires) | corrélée (de type Eth2), comptée en sièges du comité : isolée, slash_equivocation_lone_percent = confiscation de 50 % (les autres 50 % rendus après 180 j), ≥⅓ corrélés → confiscation de 100 % (à la Foundation) | isolée : exclusion (nouvelle mise en jeu possible) ; cartel : exclusion + liste noire | isolée : nouvelle mise en jeu après la restitution à 180 j + le délai de déblocage ; cartel : aucun |
| Falsification de preuves | confiscation de 100 % (à la Foundation) | exclusion + liste noire | aucun |
| Échec d'attestation TEE (attestations du niveau HARD uniquement) | confiscation de 100 % (à la Foundation) | exclusion + liste noire | aucun |
| Disponibilité — indisponibilité > 300 blocs | slash_liveness_percent = 1 % | mise à l'écart | un_jail après ≥ 1 h |
| Indisponibilité prolongée > 24 h | validator_extended_downtime_slash_percent = 5 % | exclusion | rejoin avec complément intégral de la mise en jeu |

La collusion, la falsification et le TEE restent à 100 % fixes (fraude étayée par des preuves). L'équivoque est la seule classe corrélée
et récupérable (une double signature isolée est le plus souvent un bogue honnête de bascule) ; sa fraction corrélée est le
nombre de sièges fautifs rapporté aux sièges du comité de la session. Les valeurs de pénalité des lignes de disponibilité,
l'échelle de SLA qui les remplace, les classes de faute DA et toute part revenant au rapporteur relèvent de
E.61.

- **R11.3a — Preuves de confiscation objectives.** Les preuves de chaque ligne de cette table **DOIVENT** être objectives :
revérifiables en chaîne à partir d'artefacts signés (rapports d'équivoque BABE, preuves de bifurcation AlephBFT,
justifications contradictoires, artefacts attestés) ou à partir des enregistrements de SLA de l'état finalisé (R15.5c). Elles
**NE DOIVENT PAS** reposer sur un chiffre d'indisponibilité ou un score fourni par root. Un chemin root **PEUT** subsister pour
les urgences de gouvernance. Toute garantie confisquée va
à 100 % à `FLOPFoundationAccount`, sans brûlage (§9.3, R9.10). La mise en jeu d'un opérateur est uniquement une mise en jeu propre (la mise en jeu
déléguée par des tiers est interdite) ; là où subsiste un soutien parrainé hérité ou de testnet (E.32), l'ordre
des pertes impute d'abord la mise en jeu propre de l'opérateur, puis les parrains, au taux de la faute (les entrées héritées de la cascade
des délégateurs sont obsolètes).

<small>Morceau 082 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### Justification et sources (non normatif)

Provenance : portée de R11.2b limitée au paiement,
`D-0409` (réconciliation de la table de confiscation), `D-0420` (équivoque corrélée), `D-0419`
(verrou de confiscation à la sortie de mise en jeu), `D-0529` (aucun brûlage ; 100 % des confiscations à `FLOPFoundationAccount`),
`D-0530` (mise en jeu propre de l'opérateur uniquement ; cascade de délégation obsolète). La passe P0 sur l'économie des agents (INV-02, `fail_task`, nonce de session, atomicité
du versement) a clos les quatre invariants signalés comme non appliqués. Fondements :
`formal-specs-agent-economics.md`,
session-work-verification-gap.md,
fee-design.md,
economic-security-proofs.md,
network-valuation.md (plancher couplé à la valeur `V_booked = a·n_eff + b·n_eff² + c·v̄·D₂`, C5/D-0413). Formel : `FlopSpecs/Security.lean`
(`StakingSlashing`, `CoCVoC`), `FlopSpecs/Sessions.lean`,
`reference_session_gn_integrity.qnt`. État :
annexe H.

### 12. Les agents, acteurs du marché — sessions et règlement

Les consommateurs de calcul de FLOP sont des **agents d'IA autonomes et stratégiques**. Cette section spécifie le chemin de
règlement qu'ils utilisent (sessions à flux attesté), les plafonds par identité qui les bornent, et la classe de menaces
d'acteurs du marché qu'ils créent.

#### 12.1 Sessions — flux attesté et règlement agrégé

L'inférence se règle par **`pallet_compute_channel`** — l'unique chemin de distribution de l'inférence (l'ancien
rail RPC par tâche, à 4 extrinsèques, est supprimé). Un cas nominal coopératif comporte deux inclusions principales de cycle de vie,
`open_channel` et `settle` ; la clôture unilatérale, la publication de preuves, l'escalade et les litiges ajoutent des appels.
Les octets et le coût de vérification du règlement ne sont pas constants : `settle` transporte et vérifie les tours soumis,
les signatures et les chemins de Merkle ; la recherche de doublons par paires est quadratique en nombre de tours soumis. Le
flux d'inférence reste hors chaîne, mais le débit dépend des octets encodés, du poids dans le runtime, des appels de
preuves, de la charge du comité et de la capacité en GPU (E.46).

<small>Morceau 083 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R12.1a — Capacité réservée et répartition des frais.** Le séquestre déposé à `open_channel` **est** le paiement de la
capacité réservée ; la sous-utilisation **NE DOIT PAS** être remboursée. Les seuls chemins de remboursement sont une expiration
pour non-livraison, un litige pour fraude confirmé, ou une session en échec ou terminée par anticipation (R12.1d). Au règlement
(`settle`, `certificate_settle` ou `force_settle → finalize`), le montant `payable` réglé **DOIT**
être réparti : `inference_fee_miner_share_ppt` = 85 % au mineur,
et `inference_fee_validator_share_ppt` = 15 % au
pool des validateurs (D-0525). L'affectation de 1 % au pool d'audit
(`audit_fee_split_ppm` = 10 000 ppm) **DOIT** être prélevée sur la part de 15 %
des validateurs pour financer les audits de vérification ; le reste de la jambe des validateurs est distribué
au sein du pool selon la pondération de R9.5. Pour le profil 1 prospectif de D-0545, la répartition entière exacte est
`validatorGross = floor(payable × 150 / 1000)`, `audit = floor(payable × 10000 / 1000000)`,
`standard = validatorGross - audit` et `miner = payable - validatorGross`.
La part standard **DOIT** financer de façon atomique le compte de crédit dédié des validateurs et des parrains ;
elle **NE DOIT PAS** émettre de jetons ni utiliser son amorce de dépôt existentiel, financée de façon indépendante.
Des indices globaux d'adossement, à sièges égaux et par siège, préservent les fractions de bénéficiaire gagnées et
la propriété des parrains ; les restes partagés sont réservés aux frontières de cohorte (D-0545, R9.13).
Cette répartition s'applique à toute sortie de paiement d'inférence du profil 1, y compris la perte en DA de la transcription,
sans changer la politique de remboursement ni de pénalité de cette sortie. Les canaux sans profil ou de profil 0 conservent
exactement leurs sorties historiques, y compris le paiement brut hérité au mineur en cas de perte en DA.
Les nouvelles signatures d'offre **DOIVENT** lier le profil 1 après l'activation. Les profils inconnus et un
registre activé qui n'est pas prêt **DOIVENT** être refusés à échec fermé ; une faute ne peut pas rétablir l'admission héritée.
L'activation exige un carnet à terme financé vide, et les nouvelles admissions à terme restent fermées
sous ce profil réservé au comptant. Les sorties à terme existantes sont préservées.

<small>Morceau 084 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R12.1b — Transcription.** L'enclave (ou, sur le chemin SOFT, la clé de session du mineur) **DOIT** signer l'empreinte de feuille
de transcription de 32 o de chaque tour dans un accumulateur de Merkle glissant. L'annexe F.3
est l'unique définition de la feuille et la règle des versions acceptées ; V3 est le format actuel de liaison TOPLOC pour un
canal portant un marqueur `ChannelDecodePolicies`. L'unicité est donnée par `channel_id ‖ turn_index` ; la protection contre le
rejeu est le compteur monotone. Avant d'accepter une sortie, l'agent **DOIT** vérifier la feuille signée
et la racine cumulée, et contresigner le tour avec l'acquittement d'agent par tour de l'annexe F.3, qui porte sur l'empreinte de la feuille
et les entrées de temps. Le règlement transporte le reçu d'agent v1, distinct, qui lie `channel_id`,
`final_root`, `aggregate_gn` et `payable` exactement comme le définit l'annexe F.3. `settle` publie la racine
finale + le `G_n` agrégé. Ces signatures prouvent un accord sur un reçu et sur une somme ; elles ne prouvent pas que la
sortie résulte de l'exécution déclarée. Le chemin coopératif actuel paie immédiatement le séquestre privé
et n'émet aucun crédit de travail public (R11.2b). L'éligibilité future aux récompenses après audit et la
récupération du crédit historique après une fraude tardive restent ouvertes dans
E.44.

- **R12.1c — Liaison au modèle propre à chaque niveau.** Les appels `open_channel` et `settle` du niveau HARD **DOIVENT** vérifier la
racine mesurée de la preuve (§3.3) par rapport au registre (`ModelRegistryQuery::verify_measured_root`) ; une
racine erronée au règlement **DOIT** entraîner le rejet. Le profil SOFT n'a pas de racine mesurée par un TEE ; sa liaison au modèle et au décodage,
son prédicat de preuve, son plafond de valeur et son chemin de litige relèvent de E.33.

<small>Morceau 085 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R12.1d — Répartition en cas d'échec ou de clôture anticipée.** Sur le chemin unilatéral `force_settle → finalize`, le tarif
gagné `P = BasePerTurn·n + rate_G·G_claimed` (paiement fixe par tour sur `n` tours, plus le travail de référence
déclaré converti en unités de paiement) forme le règlement de session à payer, qui est réparti à
85 % pour le mineur et 15 % pour les validateurs (le pool d'audit de 1 % étant financé sur la jambe des validateurs) selon
R12.1a. `P` est libellé dans l'unité de base du séquestre (10⁻¹⁸ FLOP) ;
`channel_base_per_turn` vaut une unité de base. Pour un canal au comptant, `rate_G`
est le prix par `G_n` du registre des modèles, épinglé à la création du canal
(`model_registry_base_price_per_gn`, sauf si l'éditeur en a
fixé un ; D-0554, et sur le testnet FLOP D-0555) ; un canal à terme, ou un canal au comptant ouvert avant
ce runtime, utilise une
unité de base. `G_n` est l'entier en GFLOP de référence entiers de R4.4 ; le taux est un prix de tarif, non
l'affirmation qu'un `G_n` vaut une unité de base de FLOP. `force_settle` **DOIT** rejeter avec `TariffExceedsEscrow` quand `P > E` ; il
**NE DOIT PAS** écrêter `P` ni créer de jambes de versement négatives
(`pallets/pallets/compute-channel/src/lib.rs::{turn_tariff_pay,verified_work_from_turns}`). Sinon,
l'agent est remboursé de `(1−φ)·(E−P)`, et la pénalité `φ·(E−P)`
(`refund_penalty_phi_percent` = 20 %) **DOIT** être transférée en entier
à `FLOPFoundationAccount` (§9.3, R9.10), sans brûlage — jamais au mineur. Une non-livraison par la faute du mineur utilise
`φ = 0` (remboursement intégral). Conservation :
`P + (1−φ)(E−P) + φ(E−P) = E`. La restriction sur l'appelant et l'ampleur du tarif sur ce chemin relèvent de E.24.

- **R12.1e — Dépassement d'utilisation.** Traité par l'abandon ou par un `top_up_escrow` sur place (*splice-in* de Lightning) ;
l'accumulateur de `G_n` agrégé croît déjà sans borne, seul le plafond du séquestre est relevé.

<small>Morceau 086 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R12.1f — Litiges (fraude uniquement).** Règlement optimiste + bissection sur la racine de la transcription : une
contestation se résout sur un seul tour contesté (signature + vérification d'appartenance de Merkle) ; une absence de réponse
dans le délai de `channel_dispute_response_window_blocks`
**DOIT** valoir par défaut verdict de fraude → confiscation par le chemin de falsification de `miner-slashing` + remboursement de l'agent.
Les litiges ne couvrent **que la fraude au protocole** (racine mesurée fausse, `G_n` gonflé par rapport à la transcription, signatures
falsifiées, non-livraison) — **jamais la qualité des sorties.** La fenêtre de contestation
(`channel_dispute_window_blocks` = 7 j), augmentée de chaque jambe de
bissection, de la réponse terminale et d'une prolongation en état dégradé, **DOIT** tenir strictement à l'intérieur de la rétention DA `W`
(14 j), comme le spécifie R1.2a. La référence de transcription d'un règlement forcé **DOIT** être naturellement disponible
jusqu'à cette fin dans le pire cas avant d'être épinglée ; une épingle empêche l'élagage mais ne repousse pas l'expiration.
**Ont qualité pour agir** l'agent de la session (pour son propre canal) + tout validateur actif (pour tout canal) ; les contestataires
publics quelconques **DOIVENT** être rejetés avant le verrouillage de la caution.

- **R12.1g — Reprise après un blocage de la finalité.** Les échéances **DOIVENT** lire `hp_consensus::FinalizedPrefix`, et
les échéances économiques **DOIVENT** être gelées tant que la finalité est bloquée. Les fonds **NE DOIVENT PAS** être libérés à partir d'une
meilleure tête non finalisée. La reprise passe par le rétablissement de la finalité AlephBFT ou par une procédure de point de contrôle
explicitement ratifiée selon le §13.0a ; les canaux non résolus restent gelés jusqu'à ce que cette reprise établisse un préfixe
finalisé.

- **R12.1h — Durée de session et réattestation.** La confiance se reporte sur la clé d'enclave de session, attestée une seule fois à
`open_channel`. Un canal **DOIT** borner le rayon d'impact par une durée maximale `D_max` / un nombre maximal de tours `n_max`
(`channel_max_settlement_turns` plafonne un lot à 1 024), et **DEVRAIT** réattester tous les `k` tours, avec
`k ≤ min(Bond / v_turn, T_tcb / t_turn)`.

**Sort des chiffres de capacité.** Aucune cible n'est spécifiée en transactions de contrôle de session par bloc, en cycles de vie finalisés par seconde
ni en latence d'inclusion ou de finalité. D-0502 propose de retirer les anciens chiffres de 96/128 pour l'admission et de
48/64 pour les cycles de vie, parce qu'ils étaient dérivés du nombre d'appels et non de la taille sérialisée, du poids
facturé, de l'exécution sur l'état, du trafic concurrent, de la charge de service et de la finalité du réseau. L'admission reste soumise
aux portes du runtime sur les octets, le poids à deux dimensions, l'état et la validité. Un profil futur **DOIT** réserver
une marge mesurée pour le règlement et les litiges en cas de congestion, et satisfaire E.46, avant d'avancer un chiffre de capacité.

<small>Morceau 087 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 12.2 Réservation de capacité par identité

- **R12.2.** Le plafond de réservations de session en cours par identité **DOIT** être appliqué à open/force_open :
une base de `max_active_reservations_base`, plus un emplacement par tranche de
`escrow_per_reservation_slot` mise sous séquestre ; libéré à
settle/expire/timeout/fraud. Le travail par bloc est borné par le `max_gn_weight` du consensus (≤ 1 PFLOP /
charge utile). Le forçage d'audit pour les fortes valeurs et le rayon d'impact utilise
`high_value_gn_threshold` et
`audit_quantum_gn`.

#### 12.3 Classe de menaces des acteurs du marché

L'autonomie crée une surface de menace qu'aucun des modèles de cibles et de vecteurs (§3.1, §2.4, §6.2) ne couvre : la **collusion
algorithmique tacite** (des agents enchérisseurs à apprentissage par renforcement apprennent des prix supra-concurrentiels sans aucune communication), l'accaparement
du calcul, les enchères fictives ou Sybil, la manipulation des prix par l'attestation, le MEV sur le calcul et le harcèlement
par réservation. L'asymétrie de FLOP : les mineurs sous caution et sous TEE sont une *offre* difficile à dupliquer en Sybil, tandis que les agents, légers, sont
une *demande* facile à dupliquer en Sybil ; le coût Sybil du §2.4 **DOIT** donc s'étendre au côté de la demande (une
`agent_identity_min_stake` enregistrée + la réservation = un plancher de capital linéaire en
nombre d'identités). Le registre actuel réserve ce minimum et ne le brûle ni ne le confisque. La mise en jeu
au-dessus du minimum peut être retirée, mais aucun chemin libérant le minimum lui-même n'est encore spécifié ; tant
qu'il n'y en a pas, le plancher est donc un capital verrouillé par identité plutôt qu'un dépôt remboursable.

- **R12.3.** Une réponse à la collusion **DOIT** perturber le mécanisme (tirer de nouveau l'enchère au hasard, rendre la
grille plus grossière, injecter de la demande synthétique) plutôt que punir des individus (pas d'intention prouvable). Les indicateurs de surveillance
(effondrement de la dispersion des enchères, rapport détenu / en circulation, utilisation → rareté) alimentent à la fois le détecteur et le
gouverneur du §9.2.

<small>Morceau 088 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 12.4 Modèle d'adversaire cryptographique

Toutes les preuves de cette spécification supposent un **adversaire PPT classique** (`Crypto.lean` est un modèle symbolique
de Dolev–Yao). Elle n'est **pas** résistante au quantique : un adversaire quantique à grande échelle casse
sr25519/ed25519/secp256k1 (Shor) et divise par deux la sécurité de SHA-256 en préimage (Grover). La migration post-quantique
est **hors périmètre** tant qu'une primitive PQ n'est pas sur la feuille de route ; la frontière est explicite
(`crypto.quantum_adversary`, trusted/todo).

#### 12.5 Unité de calcul FLOP (FCU)

Une FCU est une créance à terme, prépayée et sous caution, sur de l'inférence vérifiée, libellée en
travail de référence plutôt qu'en débit de pointe du matériel. L'objet standard associe
1 000 000 G_n (10¹⁵ FLOPs de référence sous un profil de mesure identifié) à un
modèle épinglé, choisi par l'acheteur et pris en charge par le fournisseur ; à un délai d'achèvement maximal de 1 000 ms
pour chaque segment éligible après l'acceptation par le mineur ; et à un début de livraison par défaut
à 12:00 UTC le jour calendaire J+7, avec une fin explicite. Ces entrées de l'objet et la
politique de service ci-dessous sont ratifiées par D-0538.
La quantité, la capacité d'admission, la durée du service et la latence des segments acceptés sont
des dimensions distinctes ; sept jours sont un délai de préavis, non la durée du service ni un
rendez-vous de règlement synchronisé.

Le mécanisme à terme conservé comprend les offres et les enchères financées, l'enregistrement avant l'entropie,
le prépaiement en FLOP et les cautions distinctes, la capacité calibrée et le quota, la vivacité et la disponibilité,
l'engagement ferme (*take-or-pay*), la comptabilité de la livraison partielle et de la défaillance, les dispositions de secours, la cession,
les unités de détenteur divisibles et leurs transferts, les contrôles de lot et de poussière, les tirages partagés, les distributions à retirer,
la vérification et les litiges de session, les gardes de pause et un fil de marché à terme distinct.
L'objet standardisé se compose avec ces obligations et avec la politique de service ci-dessous. La conformité de l'implémentation est en H.5.

**R12.5a — Libellé et précision.** Une FCU **DOIT** désigner 1 000 000 de G_n
entiers sous son profil de mesure épinglé. Les soldes **DOIVENT** utiliser des G_n entiers, ce qui donne
une précision comptable de 0,000001 FCU. La précision comptable **NE DOIT PAS** fixer la
détention indépendante minimale ni la taille des segments d'inférence éligibles.

<small>Morceau 089 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**R12.5b — Comptabilité de la quantité et de la capacité.** Les conditions de l'acheteur **DOIVENT** préciser
la quantité entière de travail, le modèle et le profil pris en charge et la fenêtre de livraison ; elles
**NE DOIVENT PAS** exiger un débit en FCU par seconde saisi par l'acheteur ni un montant de tirage rationnel
quelconque. Le travail restant **DOIT** être égal au quota acheté moins le travail consommé
vérifié. Les allocations de tirage actives **DOIVENT** utiliser des unités de réservation entières, rester dans
le plafond d'allocation agrégé du parent et préserver les droits de tirage en cours existants.
La clôture, le transfert ou la revente d'une allocation **NE DOIT PAS** rétablir le travail consommé.
Les comparaisons internes de capacité **DOIVENT** utiliser une arithmétique entière large et vérifiée et
**DOIVENT** rejeter les dépassements. Une moyenne quota / durée **NE DOIT PAS** tenir lieu de
règles distinctes d'admission de charge de travail et de concurrence, ni de SLA des segments acceptés. Le temps
écoulé **NE DOIT PAS**, à lui seul, débiter la quantité de travail.

**R12.5c — Propriété et lots.** Le lancement bilatéral **DOIT** exiger la propriété de la position
entière. La première phase partagée **DOIT** exiger que chaque détention non nulle soit d'au
moins `ceil(reservation_total_gn / 10)` et **DOIT** admettre au plus dix détenteurs après
un transfert. Les transferts **DOIVENT** préserver le total des unités de détenteur, le travail livré,
les conditions du contrat, le prépaiement d'origine et la caution. Une sortie complète **NE DOIT PAS** être
rejetée au seul motif que son remplaçant est compté avant le détenteur sortant.
Des incréments de transfert plus petits **PEUVENT** être utilisés entre détenteurs existants lorsque toutes
les détentions non nulles qui en résultent respectent le plancher. Un plancher de détention plus bas exige une
décision qui remplace celle-ci. Les unités de détenteur **NE DOIVENT PAS** être présentées comme du travail neuf non
tiré quand la réservation a déjà été en partie consommée.

**R12.5d — Paiement primaire et secondaire.** Le prépaiement du calcul et les cautions du fournisseur
**DOIVENT** conserver leurs comptabilités distinctes en FLOP. Le paiement d'une vente secondaire **DOIT** aller
au détenteur vendeur et **NE DOIT PAS** répéter le paiement d'origine au fournisseur.
Une revente payante **DOIT** lier sa réservation, son vendeur, sa quantité, son prix total en FLOP
entiers, son expiration, son identifiant non réutilisable et l'instantané du travail livré. L'exécution **DOIT**
revalider les droits disponibles, les limites de détenteurs et de lots, les tirages actifs et cet instantané ;
la consommation de l'annonce, le paiement et le transfert de propriété **DOIVENT** être atomiques. Toute jambe en
échec **DOIT** laisser inchangés tous les soldes, les droits et l'état de l'annonce touchés par l'échange. Les frais
d'extrinsèque ordinaires restent soumis aux règles de paiement des transactions de la chaîne. L'annulation
et l'expiration d'une annonce **DOIVENT** permettre un nettoyage borné sans rembourser
l'achat de calcul d'origine. Les exécutions d'une annonce entière **DOIVENT** utiliser le montant
exact affiché ; un prix exécuté en partie exige une politique d'arrondi spécifiée séparément.

<small>Morceau 090 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**R12.5e — Obligation de service.** La propriété fractionnaire **NE DOIT PAS** affaiblir le délai d'achèvement
maximal de 1 000 ms après l'acceptation par le mineur d'un segment éligible. La mise en file,
la mise en lots, l'exécution et la disponibilité de la sortie complète à la frontière de livraison contractuelle
du fournisseur **DOIVENT** tenir dans cette borne. La réception de l'accusé d'acceptation
**NE DOIT PAS** la faire repartir. La latence Internet du client est une télémétrie distincte.

**R12.5f — Série de livraisons calendaires.** Les nouvelles offres primaires de FCU standardisées **DOIVENT**
prendre en charge les `fcu_delivery_series_count` dates de début futures
du calendrier UTC, de J+1 à J+14, où J est la date UTC de l'achat primaire qui fait
autorité. Chaque début **DOIT** être à 12:00 UTC ; J+0 et J+15 ou au-delà **NE DOIVENT PAS** être
admis comme nouveaux débuts primaires. J+7 reste le choix par défaut. Le nombre de séries
**NE DOIT PAS** plafonner la quantité de FCU, les positions en cours ni la durée de livraison. Les positions
**DOIVENT** conserver leurs début et fin UTC absolus ainsi que le fournisseur, le profil et les conditions existants lors
du changement de jour calendaire et de la revente ; une étiquette relative J+n **NE DOIT PAS** désigner des droits de
remplacement ni recréer du travail consommé. La phase temporelle de livraison **DOIT** être dérivée de
la fenêtre immuable : planifiée avant le début, en livraison du début jusqu'à la fin, et
fenêtre terminée à la fin ou après. La phase temporelle **NE DOIT PAS** accorder de droits financés ni
passer outre les gardes d'annulation, de défaillance, de pause ou de règlement. Aucun nouveau travail **NE DOIT** être
accepté après la fin de la livraison. La fin d'une fenêtre **NE DOIT PAS** valoir règlement financier
ni éteindre des créances. Un nombre de blocs à la cadence cible **NE DOIT PAS** se substituer à une preuve UTC.

**R12.5g — Preuves d'activation.** L'activation de l'objet standardisé **DOIT** rester
bloquée jusqu'à ce que la politique de service ratifiée soit implémentée, que le profil immuable
admis soit épinglé, que l'économie empirique, y compris les coûts de la réserve SLA et des témoins,
soit calibrée, et que le pilote physique soit qualifié.
Un profil de diagnostic, une signature, un test simulé ou une preuve arithmétique **NE DOIT PAS** tenir lieu de
qualification physique des temps ni établir une racine de confiance d'horloge indépendante.

<small>Morceau 091 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**R12.5h — Pause des nouvelles expositions et vidange.** L'admission financière primaire des FCU **DOIT**
être en pause par défaut, indépendamment de la configuration empirique et du disjoncteur de
confiscation pour défaillance. Root **PEUT** modifier cet indicateur d'admission alors qu'il existe des obligations
ou des pools non réclamés. Pendant la pause, le financement de nouvelles offres, le dépôt d'enchères, les engagements de
réclamation de mineur qui verrouillent des cautions, l'acceptation d'offres à terme et l'adjudication des enchères gagnantes
**DOIVENT** être rejetés avant tout mouvement d'argent. Les remboursements d'enchères sans gagnant **DOIVENT** rester disponibles.
Le service des positions existantes, les tirages, les transferts et les reventes, l'annulation, le règlement,
les remboursements, les réclamations de distribution et la libération des cautions **DOIVENT** conserver leurs règles existantes.
La levée de la pause **NE DOIT** contourner aucune autre porte d'activation ou d'éligibilité. Les événements
indexés **DOIVENT** exposer la provenance et l'historique inconnu, sans jamais fonder une autorité
d'admission sur des preuves manquantes. Décision : D-0537.

**R12.5i — Politique de service qualifiée immuable.** Un profil admis par la gouvernance
**DOIT** épingler les octets et la racine du modèle, le compteur, la précision, la politique de décodage et de cache, le contexte,
les limites de préremplissage et de sortie, les frontières de segment, la concurrence, la frontière d'entrée et de livraison,
deux identités de témoin exploitées indépendamment et les preuves de qualification. Les profils
inconnus **DOIVENT** rejeter les nouveaux contrats. Le retrait **DOIT** arrêter les nouveaux contrats tout en
préservant les conditions vendues ; une révocation de sûreté en urgence **PEUT** mettre en pause les nouvelles exécutions mais
**NE DOIT PAS** supprimer les droits de règlement, de remboursement ou de reprise. Les changements de modèle ou de compteur
**DOIVENT** créer une nouvelle empreinte. Le pilote **DOIT** utiliser un seul segment en cours par réservation ;
les engagements qui se chevauchent à l'échelle du mineur et le travail physique en attente de l'ensemble des détenteurs,
des profils et des réservations **DOIVENT** partager un registre de capacité atomique. Une moyenne quota / durée
**NE DOIT PAS** se substituer aux limites qualifiées de charge simultanée.

<small>Morceau 092 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**R12.5j — Admission et autorité du calendrier.** Une demande éligible complète présentée à
l'entrée contractuelle **DOIT** recevoir une acceptation ou un refus signé dans le délai de
`fcu_acceptance_budget_ms`. Les droits financés qui restent dans
les bornes contractuelles de concurrence et de charge de travail **DOIVENT** être servis ; un refus injustifié
prouvé ou une décision manquante **DOIT** conserver les recours gardés d'annulation et de défaillance,
sans ristourne pour nouvelle tentative. Les nouvelles tentatives **DOIVENT** préserver l'identité d'exécution et les horloges d'origine.
La qualification **DOIT** borner chaque opération sur l'historique conservé et mesurer le
chemin complet de la décision signée, lectures, vérification et écritures durables comprises,
à l'historique, à la taille d'enregistrement et à la charge simultanée maximaux, dans le budget d'admission. Une
borne d'historique vendue **DOIT** couvrir toutes les livraisons permises, être authentifiée et fixée
avant le financement, et tenir dans l'implémentation du service ; elle **NE DOIT PAS** tronquer
des preuves ni introduire une coupure ultérieure sur des droits vendus.
La durée par défaut **DOIT** être d'un jour UTC ; la durée choisie **PEUT** être de 1–30 jours entiers ;
le pilote **DOIT** utiliser un jour. L'éligibilité des nouvelles demandes **DOIT** prendre fin
`fcu_acceptance_budget_ms` +
`fcu_accepted_chunk_max_ms` (1 100 ms aux valeurs de l'annexe A)
avant la fin de la livraison vendue, ce qui laisse en entier les budgets d'admission et de segment accepté. Le J de R12.5f
**DOIT** provenir de l'horodatage UTC validé du bloc d'achat finalisé. La fraîcheur
**DOIT** reposer sur un état finalisé authentifié ; les nouvelles admissions **DOIVENT** être mises en pause quand
son âge, borné de façon prudente, dépasse
`fcu_finality_freshness_ms` ou quand l'UTC est ambigu.
Une pause **NE DOIT PAS** remettre les horloges à zéro, prolonger les fenêtres vendues ni lever des obligations.

**R12.5k — Mesure indépendante des temps.** Les deux témoins présélectionnés **DOIVENT** authentifier
les mêmes événements d'exécution, d'acceptation par le mineur et de disponibilité de la sortie complète.
Le vérificateur **DOIT** supposer qu'au moins un témoin indépendant est honnête et combiner
les bornes par leurs intervalles englobants prudents, jamais par leur intersection ni par l'observation
la plus rapide. « À temps » **DOIT** exiger des événements ordonnés et une borne supérieure de latence
d'au plus 1 000 ms ; « en retard » **DOIT** exiger une borne inférieure supérieure à 1 000 ms ;
les autres bornes valides **DOIVENT** rester sans conclusion. Des preuves manquantes ou contradictoires
**NE DOIVENT PAS** établir « à temps », « en retard » ni une fraude. Une signature de mineur, un transport d'horloge
authentifié ou un TEE **NE DOIT PAS**, à lui seul, établir une mesure physique indépendante des temps.

<small>Morceau 093 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**R12.5l — Travail livré et responsabilité SLA distincte.** Une sortie correcte et disponible,
dont l'exécution est vérifiée, **DOIT** consommer une seule fois ses G_n entiers réels, y compris une sortie en retard
ou dont les temps sont sans conclusion. Sans sortie disponible vérifiée, le travail **NE DOIT PAS**
être débité. Chaque réservation d'origine **DOIT** avoir une réserve SLA en FLOP natifs financée séparément,
R = P, où P est le prépaiement d'origine au fournisseur et Q > 0 son quota.
Tous les nouveaux crédits SLA **DOIVENT** partager cette réserve et le plafond P, indépendamment des prix
de revente. Le séquestre, le complément de prix de disponibilité, la caution et la cascade de défaillance existants **DOIVENT**
rester distincts et inchangés. Les crédits SLA sont une indemnisation supplémentaire ; le plafond P
**NE DOIT PAS** plafonner les remboursements ni les dommages de défaillance existants. Un travail livré et indemnisé
**NE DOIT PAS** être aussi classé comme non livré par le règlement de défaillance.

**R12.5m — Transitions et finalisation des créances.** Une créance **DOIT** avoir pour clé la chaîne,
la réservation et l'exécution acceptée unique, lier le g livré vérifié, l'identité immuable
de la sortie et du reçu et l'instantané d'origine du détenteur et du tirage concernés, et n'admettre
qu'une responsabilité au plus pour les causes de retard et de défaut de preuve réunies. La preuve des temps **DOIT**
être due `fcu_timing_proof_grace_ms` après
l'échéance contractuelle d'achèvement. Des temps manquants ou sans conclusion à cette échéance
**DOIVENT** créer une créance provisoire pour défaut de preuve ; une sortie dont le retard est prouvé **DOIT**
créer cette même créance ou la requalifier. Une preuve « à temps » présentée dans les délais et vérifiée indépendamment
**DOIT** lever une créance provisoire. Des preuves contradictoires **DOIVENT** rester contestées,
dans l'attente de l'arbitrage autorisé existant, la réserve restant grevée. Une défaillance ordinaire du fournisseur
ou d'un témoin **NE DOIT PAS** lever la responsabilité de preuve. Les contestations **DOIVENT** rester
possibles jusqu'à la plus tardive de ces deux dates : la fin de la livraison plus
`fcu_sla_challenge_ms`, et la limite existante des litiges et de la
DA. À cette limite, une créance non contestée et non résolue, pour défaut de preuve ou pour retard,
**PEUT** devenir définitive par le chemin de règlement finalisé et authentifié ; une créance contestée
dans les délais **DOIT** attendre un verdict définitif authentifié. Les créances définitives
ordinaires **NE DOIVENT PAS** être annulées ni reprises.

<small>Morceau 094 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**R12.5n — Transfert, clôture et libération de la réserve.** (F, U et C tels que définis en R12.5o.) Le travail physique en attente et
les reçus de calcul non réglés **DOIVENT** être rapprochés, sous un historique de journal canonique sans retour
en arrière, des tâches d'exécutant idempotentes et des barrières monotones, avant un transfert,
une clôture ou une défaillance. La revente financière **NE DOIT PAS** changer le coordinateur des reçus ;
ce changement **DOIT** rester une cession contresignée séparément. Des créances monétaires
historiques **NE DOIVENT PAS**, à elles seules, bloquer la revente ni déplacer leur bénéficiaire. La réserve
**NE DOIT PAS** être libérée avant la limite de soumission et de contestation, le rapprochement de l'exécution en attente
et des reçus, et le paiement ou le grèvement de chaque créance payable. Après la
limite, quand aucune autre créance ordinaire n'est recevable, un U non résolu **DOIT** conserver
au moins `floor(P * (F + U) / Q) - C` en réserve. La pause systémique et les garde-fous de
D-0430 **DOIVENT** conserver leur périmètre existant.

**R12.5o — Comptabilité des crédits finalisés.** Soit Y les G_n livrés vérifiés cumulés, F les G_n indemnisables finalisés
cumulés, U les G_n indemnisables provisoires uniques et C les crédits SLA irréversibles cumulés.
Le registre **DOIT** maintenir `0 <= F <= Y <= Q`, `F + U <= Y` et
`C = floor(P * F / Q) <= P`. Seule l'éligibilité définitive **DOIT** entrer dans F/C. La finalisation
d'un g unique **DOIT**, de façon atomique, le retirer de U, payer au bénéficiaire d'origine
`floor(P * (F + g) / Q) - C`, faire avancer F/C et marquer la créance comme définitive. F/C **NE DOIVENT PAS**
diminuer ni être remis à zéro lors d'une revente, d'une pause, d'une clôture ou d'une défaillance. L'ordre canonique de la chaîne
finalisée **DOIT** attribuer les atomes de monnaie ; le versement total est invariant par partition, tandis que
l'arrondi peut attribuer un atome de monnaie différemment entre les bénéficiaires.

<small>Morceau 095 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### Justification et sources (non normatif)

L'explorateur de référence affiche les quantités exactes de FCU à six décimales, les prix des fournisseurs
et les montants des recours en FLOP. L'historique financier indexé conserve l'empreinte du bloc et la
provenance meilleure tête / tête finalisée. L'observation d'un événement de pause ne confère aucune autorité d'activation ni
d'achat ; c'est l'état qualifié de la chaîne qui détermine l'éligibilité. Les enregistrements existants
montrent leur fenêtre de blocs d'origine. Les projections natives UTC, de profil et de réserve restent
un travail d'intégration dépendant, et la qualification du service et de l'économie est encore en attente.

Provenance : D-0538
(politique de service ratifiée ; la qualification reste en attente), D-0536
(horizon de réservation et portes d'activation conservées), D-0534
(règles de représentation et de paiement), proposition FCU consolidée.
Le raffinement des temps absolus préserve les deux intervalles d'événements authentifiés, et non
leur seule plage de temps écoulé. Des intervalles d'achèvement disjoints ne peuvent pas être des
raffinements. Ces résultats arithmétiques supposent des bornes valides et authentifiées
indépendamment ; ils n'établissent ni l'exactitude de l'exécution ni une racine de confiance d'horloge.

Un travail vérifié positif borne par le quota le nombre de livraisons conservées ; cette borne de
stockage n'établit pas une performance d'admission mesurée.

Une FCU sur un jour, c'est 1 000 000 d'atomes sur 86 400 secondes. Le lot quotidien exact de 54 FCU
de l'interface à débit entier qui précédait est une limitation en cours de suppression, non
la coupure minimale. Le débit n'est pas une promesse supplémentaire faite à l'acheteur.

<small>Morceau 096 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

Provenance : `D-0403` (sessions à réservation de capacité), `D-0422` (sessions en échec remboursables), `D-0424`
(qualité pour agir dans un litige), `D-0427` (cible de débit retirée), `D-0430` (matrice des états dégradés), `D-0501`
(clarifications sur la vérification, la finalité, les unités et la portée des affirmations), `D-0502` (sort des chiffres de capacité), `D-0511`
(définitions canoniques de la transcription de session et du reçu), `D-0529` (aucun brûlage à l'échelle du protocole ; la pénalité
`φ·(E−P)` de R12.1d va à `FLOPFoundationAccount`). Les menaces sont cadrées sur
OWASP Agentic Top-10 (2026) + ATFAA/STRIDE + MITRE ATLAS. Des expériences contrôlées d'enchères répétées montrent
que des enchérisseurs LLM produisent des résultats supra-concurrentiels sur de petits marchés et reviennent vers la concurrence à mesure que
le nombre d'enchérisseurs augmente ([Tolety 2025](https://arxiv.org/abs/2511.21802)) ; cela fonde empiriquement R12.3, mais
n'est pas une hypothèse du théorème formel de dissuasion. Fondements :
agent-market-threat-and-compute-economics.md,
agent-swarm-collusion-design.md (détecteur de dispersion des enchères + de niveau de prix, perturbation du mécanisme, ABM reproductible),
r2-payment-channel-sessions.md,
session-matching-orderbook-vs-agent-select.md,
session-migration-semantics.md,
f1-f2-store-of-compute-and-network-survival.md,
compute-spot-market-formation.md,
frcr-methodology-v0.md,
triz-ifr-agent-market-ideas.md (passe C-TRIZ : IFR du système,
registre des contradictions ouvertes, groupes vérification / découverte / équité),
agent-demand-discovery-mechanisms.md (boucle de demande
des agents : besoin typé, preuve au comptant bornée, propagation des reçus, engagement FCU gradué),
proposition d'objet FCU (exigences, matrice complète des fonctionnalités et décisions d'application non résolues),
proposal-capacity-reservation-units.md (FCU —
calcul à terme sous caution, ratifié en tant que D-0434 ; implémentation sous forme de canaux à date future),
term-curve-methodology-v0.md (la courbe à terme observationnelle
des FCU : règlements terminaux sous caution uniquement, tranches 1d/7d/30d, médiane pondérée par les quantités sous des
planchers de publication — jamais mélangée au FRCR au comptant),
dispute-window-rightsizing.md (l'analyse du redimensionnement
de 7 j → ~1 j, différée).
Groupe sécurité des agents :
security-across-domains.md,
agent-security.md,
agent-specific-security.md. Formel :
`DemandSideSybil.lean`,
`ChannelPayoutLiveness.lean`,
`FlopSpecs/Sessions.lean`,
`studio-specs/reference-channel-settlement/reference_channel_settlement.qnt`. `ChannelPayoutLiveness::escape_safe` modélise l'ancienne
échappatoire par la meilleure tête et n'est pas un témoin pour R12.1g après D-0501 ; son remplacement, sûr vis-à-vis de la finalité, demande un nouveau
témoin. `DemandSideSybil.lean` tient séparés le capital et les incitations : `postedCapital` est une exposition,
`postedCapital_ge_card_mul_floor` ne prouve que la borne de capital linéaire en nombre d'identités, et
`individual_deterred_iff` exige, pour qu'il y ait dissuasion, un coût irrécupérable explicite plus la valeur de continuation
perdue ; yellowpaper#58 applique cette séparation au plancher actuel. Les observations propres à une place de marché, rapportées
dans yellowpaper#30 et yellowpaper#34, sont des entrées de conception non vérifiées, non des règles : la dispersion des arrivées
(coefficient de variation des intervalles entre arrivées) et les signaux temporels et structurels qui échappent au comptage par paires des opérations fictives sont
des indicateurs candidats. Le `turn_ack_message` livré (`sdk/typescript/src/compute-channel/transcript.ts` et
`sdk/rust-compute-channel/src/transcript.rs`) n'a ni étiquette de domaine ni octet de version ; comme la feuille de
transcription, il repose sur sa liaison `channel_id ‖ turn_index`, et la modification de l'une ou l'autre préimage est hors périmètre
ici. Preuves de relecture :
prepublication-evidence.md. État :
annexe H.

<small>Morceau 097 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### 13. Sémantique des défaillances — matrice acteur × défaillance

Sémantique des défaillances lisible par machine, acteur par acteur : **défaillance → signal de détection → réponse du protocole → ce que
l'agent observe → reprise.** Modèle d'adversaire : les agents sont rapides et peuvent être malveillants ; les mineurs peuvent être
malveillants ; les validateurs peuvent tomber en panne ou se concerter. Les lignes marquées **[GAP]** ne sont pas traitées ou pas spécifiées (indexées dans
l'annexe E) ; les lignes marquées *[OOS]* sont hors du périmètre du protocole, par conception. L'**état d'implémentation** ligne par ligne
se trouve dans l'annexe H. Les défaillances économiques de masse
(chaînes d'exode C1–C7) sont dans f2-exodus-threat-model.md.

#### 13.0 Politique de règlement en état dégradé (normatif)

**R13.0.** Une réparation de vivacité **PEUT** prolonger ou mettre en pause une fenêtre, mais elle **NE DOIT PAS** convertir des preuves manquantes ou périmées
en paiement au mineur. Chaque ligne d'état dégradé ci-dessous est une politique de règlement normative :

| R-id | Composant | État dégradé | Politique de règlement |
| --- | --- | --- | --- |
| R13.0a | Finalité | la tête finalisée est bloquée | geler les échéances économiques cadencées par la finalité ; mode sans échec / reprise par point de contrôle uniquement |
| R13.0b | DA | transcription temporairement indisponible | prolonger l'échéance en cours (contestation ou réponse) une fois par canal, de channel_dispute_response_window_blocks ; ni paiement ni confiscation sur la base de preuves manquantes |
| R13.0c | DA | transcription irrécupérable après le seuil de réparation | remboursement du séquestre à échec fermé (*fail-closed*) + restitution de la caution du contestataire ; pas de confiscation du mineur pour fraude |
| R13.0d | Attestation | fraîcheur de l'attestation du canal dépassée | rejeter le règlement jusqu'à la réattestation ou la résolution par le chemin d'expiration ou d'état dégradé |
| R13.0e | Attestation / service de vérification | quorum ou service indisponible | mettre en pause uniquement les horloges qui dépendent de l'attestation, dans la limite du plafond attestation_outage_pause_cap_blocks (4 h) ; les canaux sans rapport continuent |
| R13.0f | Porte de gouvernance | proposition sous verrou temporel, en pause ou rejetée | préserver l'état actuel ; pas de repli implicite sur un autre paramètre |

<small>Morceau 098 — traduit à la main, sans achat.</small>

#### 13.1 Mineur (malveillant ou en panne)

| ID | Défaillance | Détectée par | Réponse du protocole | Recours de l'agent |
| --- | --- | --- | --- | --- |
| M1 | Substitution de modèle | model_hash mesuré (RTMR3 ≠ racine du registre), à échec fermé (*fail-closed*) | preuve rejetée ; fraude → confiscation de 100 % + liste noire | rouvrir ailleurs |
| M2 | G_n gonflé | garde-fou de débit (qui ne fait que rejeter) + recalcul de la transcription en cas de litige | GnTripwireRejected ; confiscation pour fraude en cas de litige | remboursement sur verdict de fraude |
| M3 | Signature de tour falsifiée / rejeu | vérification de signature + turn_index monotone | le cas de base du litige rejette ou confisque | verify_receipt échoue côté client, avant la cosignature |
| M4 | Rétention du rapport d'attestation (*quote*) ou de la transcription | blob dans la DA des validateurs, conditionné à un certificat | le règlement exige is_available ; absence de réponse à un litige → fraude | récupère depuis la DA, jamais auprès du mineur |
| M5 | Panne en cours de session | délai d'attente du tour (client) ; délai d'attente du canal (chaîne) | règlement borné par le reçu : l'ancien canal ne paie que le reçu cumulatif cosigné le plus élevé ; la queue non acquittée est bornée hors chaîne par MaxUnackedGn ; répartition D-0422 | rouvrir avec un mineur de réserve, rejouer le contexte ; la passation facultative d'un instantané KV chiffré (à l'étude) est une optimisation, jamais une dépendance du règlement |
| M6 | Lenteur / manquement au SLA | paramètre max_latency ; latence dans report_data ; EWMA (SPEC-026) | SLA économique souple : rejet au plafond + ristourne + réputation ; confiscation uniquement pour fraude sur les temps | ristourne sur manquement cosigné |
| M7 | Dérive / SDC (honnête) | tâches fantômes (*Ghost Tasks*) à réponse connue (§8.1) | confiscation bornée du séquestre — une indulgence voulue, pas une fraude | n/a (côté validateur) |
| M8 | Service sélectif / censure | rien sur la chaîne (l'appariement est hors chaîne) | couche de réputation uniquement [GAP] | réessayer auprès d'autres mineurs |
| M9 | Arrêt anticipé / troncature | chemin de clôture + reçu cosigné | le règlement coopératif paie en entier le séquestre réservé ; une clôture unilatérale, en échec ou anticipée, suit le tarif R12.1d ; pas de SLA d'achèvement | sortie partielle ; remboursement uniquement selon la règle de clôture retenue |
| M10 | Jeux sur l'intégrité de l'exécution à poids corrects (échantillonnage / cache KV — sorties fausses malgré une racine correcte) | engagements d'activation TOPLOC (niveau 2) : un quorum BFT de validateurs constatant la discordance juge la distance d'activation attestée par rapport à la bande du modèle (à échec fermé si non calibré) | discordance confirmée → confiscation pour falsification + remboursement de l'agent + clôture du canal ; ToplocFraudUpheld | les sorties plausibles mais fausses sont contestables |

<small>Morceau 099 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| ID | Défaillance | Détectée par | Réponse du protocole | Recours de l'agent |
| --- | --- | --- | --- | --- |
| M11 | Course entre sortie de mise en jeu et confiscation | arithmétique sur la hauteur de bloc | sortie de mise en jeu gelée tant qu'une session ou un litige est ouvert (verrou de confiscation) ; le délai de déblocage court après la clôture du dernier | caution présente chaque fois qu'un verdict peut tomber |
| M12 | Identités Sybil | triple rempart (§2.4) | coût par identité ; la vivacité par tâches fantômes (*Ghost Tasks*) met en échec le partage de temps | n/a |
| M13 | Sous-déclaration à la calibration (B_p bas pour un R_p² facile) | plafond MLPerf + canari de temps (§7) | aucune à ce jour [GAP] | n/a (côté acquisition progressive) |
| M14 | Canal auxiliaire TEE / exfiltration de données (niveau HARD uniquement) | silicium du fabricant [ASSUMED] ; pas de détection par le protocole | le mode CC + le chiffrement de la VRAM atténuent ; pondération de risque de la plateforme | perte de confidentialité indétectable [GAP] |
| M15 | Double réclamation d'une tâche | garde anti-rejeu ProcessedTasks | confiscation de 100 % + liste noire permanente (DoubleSpending) | n/a |
| M16 | Ambiguïté de la politique de décodage / du post-traitement | decode_policy_hash ; ensemble de politiques facultatif par modèle | politique non autorisée rejetée quand le modèle épingle des politiques ; la sémantique des transformations non identité n'est pas normalisée [GAP] | — |

#### 13.2 Validateur (consensus + DA + devoirs de leader)

<small>Morceau 100 — traduit à la main, sans achat.</small>

| ID | Défaillance | Détectée par | Réponse du protocole | Rétablissement |
| --- | --- | --- | --- | --- |
| V1 | Hors ligne (panne) | suivi de la vivacité | 1 % + mise à l'écart (>300 blocs, un_jail ≥1 h) ; >24 h → 5 % + exclusion | revenir en complétant la mise en jeu |
| V2 | Équivoque | signalements d'infraction → slash(Equivocation) | corrélée : isolée, 50 % + exclusion (50 % rendus après 180 j) ; ≥⅓ corrélés → 100 % + exclusion + liste noire | isolée : nouvelle mise en jeu possible |
| V3 | Fragment DA retenu | audits aléatoires de récupérabilité | servir ou être confisqué (Liveness bornée) | is_available faux → règlement bloqué jusqu'à la re-réplication |
| V4 | Perte DA au-delà de k | audits de fragments distincts en échec + échéance de réparation dépassée | l'indisponibilité temporaire prolonge une fois ; irrécupérable → remboursement à échec fermé (*fail-closed*) + retour de la caution du contestataire, sans confiscation pour fraude (résidu E.31 : répartition sur le dernier préfixe cosigné) | l'agent est intégralement dédommagé par le séquestre |
| V5 | Collusion (cosignature d'une fausse preuve) | réexécution indépendante de niveau 3 | confiscation de 100 % (à la Foundation) + exclusion + liste noire | le litige l'emporte sur la preuve de la transcription |
| V6 | Censure de transactions | rien (pas de surveillance de l'inclusion) | liste d'inclusion FOCIL/EIP-7805 imposée au comité par le choix de fourche (approche arrêtée ; câblage [GAP]) | règlement retardé |
| V7 | Jeux sur l'ordre / MEV | gardes d'échéance sur la tête finalisée + reçus signés | litige et finalisation commutent à une même tête finalisée (aucun avantage) ; en règlement coopératif ou forcé, l'exposition côté mineur ≤ un séquestre ; une diffusion sûre exige diffusion + maxDelay < challengeEnd (E.24) | choix de paiement borné |
| V8 | Abus du validateur leader (tâches fantômes notées par lui-même) | rien sur la chaîne ne valide la bonne formation des tâches fantômes | tâches assignées par VRF + réponses par engagement puis révélation (approche arrêtée ; câblage [GAP]) | n/a (préjudice côté mineur) |
| V9 | Manipulation de la rotation (travail fictif pour survivre à la coupe) | le classement porte sur la mise en jeu, non sur la métrique manipulable | la rotation ordonne par mise en jeu, sous réserve d'un plancher de performance minimale (D-0416) ; résidu : manipulation du plancher | n/a |
| V10 | Collusion d'audit (garde validée les yeux fermés) | les audits sont à réponse connue (blake2(audit_id‖shard)) | la liaison à la possession fait échouer la validation de pure complaisance | découverte tardive = V4 |
| V11 | Moment choisi pour la sortie de mise en jeu | l'achèvement de la sortie est bloqué tant qu'une session, un litige ou un audit est ouvert (D-0419) ; délai de 21 j face à la rétention W (14 j) et à la durée de vie d'un litige au pire cas selon R1.2a (D + (2·⌈log₂ n_max⌉ + 2)·R = 763 200 blocs = 8 j 20 h pour n_max = 1 024, R = 2 h ; en séquence, W + 8 j 20 h = 22 j 20 h dépasse 21 j de 1 j 20 h, alors qu'un départ à l'intérieur de W, sous le couplage du §1.2 763 200 ≤ W, se termine en 14 j) | la composition des marges et le gel côté validateur relèvent de E.57 ; le verrou de confiscation couvre le côté mineur (M11) | n/a |
| V12 | Capture du comité / biais d'échantillonnage | tirage uniforme parmi les sièges disponibles (R15.4a, R15.4d), à partir d'une graine hachée sur une fenêtre de VRF par bloc qui se termine avant la session, avec un repli sur l'époque, signalé par avertissement et événement, quand la fenêtre est vide (R15.4b) | queue de capture exacte, sans remise, sur des sièges égaux (ValidatorSetV2) ; δ=60 et k=10 sont des valeurs provisoires, pas une preuve sur l'influence de la graine ; l'anticipation et la taille du comité restent E.42/E.58 | n/a (prémisse de sûreté ouverte) |

#### 13.3 Quorum d'attestation des validateurs (fraction BFT)

Les validateurs actifs exécutent DCAP/dstack hors chaîne et soumettent des lots `ValidatorAttestation` ; la chaîne vérifie
des signatures distinctes de validateurs actifs par rapport à
`ceil(active_count ×``validator_attestation_threshold``).max(1)`
(2/3 par défaut).

| ID | Défaillance | Réponse du protocole |
| --- | --- | --- |
| O1 | Panne de quorum (>⅓ hors ligne) | pause ciblée pour panne d'attestation, limitée aux horloges de canal qui dépendent de l'attestation (plafond attestation_outage_pause_cap_blocks = 4 h) ; une attestation de canal périmée rejette le règlement (AttestationStale) ; pas d'arrêt global |
| O2 | Collusion du quorum (≥⅔ en collusion) | hypothèse BFT rompue ; même dissuasion que pour le consensus (validateurs avec mise en jeu, confiscables) ; pas de caution d'oracle distincte |
| O3 | Attestation sélective (censure des preuves d'un mineur) | réputation de vivacité et de couverture par validateur (approche arrêtée ; bornée — les fautes de disponibilité ne sont pas toujours attribuables) |
| O4 | Compromission de clés de validateur (sous-ensemble < ⅓) | le quorum tient toujours ; la rotation et la confiscation couvrent la compromission de clés |

<small>Morceau 101 — traduit à la main, sans achat.</small>

#### 13.4 Finalité et production de blocs

| ID | Défaillance | Réponse du protocole |
| --- | --- | --- |
| F1 | Blocage de la finalité (≥⅓ du comité hors ligne) | la production continue ; les échéances économiques sensibles à la finalité sont gelées ; l'issue en cas de blocage maximal = mode sans échec + récupération AlephBFT, ou récupération explicite par point de contrôle, jamais une finalité automatique sur le meilleur bloc ; le remplacement en bande du comité d'une session bloquée relève de E.60 |
| F2 | ≥⅓ de sièges byzantins au comité | la prémisse de sûreté d'AlephBFT est violée ; l'accord n'est plus garanti ; §2.3 et E.42 |
| F3 | Attaque à longue portée / corruption a posteriori | points de contrôle de subjectivité faible (finalisés chaque jour + mise à niveau / ensemble d'autorités) ; les clients légers s'amorcent à partir d'un point de contrôle vérifié par preuve et pas plus ancien que la fenêtre de 21 j |
| F4 | Arrêt de la production de blocs (auteurs hors ligne) | les créneaux secondaires de BABE atténuent ; AlephBFT est le moteur de finalité, non la solution de secours pour la production |
| F5 | Partition du réseau | sous la prémisse de <⅓ de sièges byzantins, un quorum insuffisant arrête la finalité ; la vivacité reprend à la réparation ou à la récupération, sans paiement sur la meilleure tête |

#### 13.5 Agent (rapide, malveillant ou en panne)

| ID | Défaillance | Réponse du protocole |
| --- | --- | --- |
| A1 | Inondation de sessions / du mempool | plafond de réservations en cours par identité (§12.2) + frais + plafonds par bloc |
| A2 | Refus de cosigner le règlement | le mineur règle unilatéralement après la fenêtre de contestation |
| A3 | Faux litiges (harcèlement) | channel_challenger_bond perdue en cas de rejet |
| A4 | Délégué emballé / compromis | plafonds de session, plafonds journaliers, disjoncteur, nonce anti-rejeu, expiration (INV-02) ; le propriétaire révoque ; perte ≤ plafonds |
| A5 | Sybil côté demande / opérations fictives / collusion tacite | jauges de surveillance ; perturbation du mécanisme ; coût Sybil côté demande (E — §12.3) |
| A6 | Harcèlement par épinglage (sessions bon marché qui épinglent des poids au bail expiré) | désépinglage sur les chemins terminaux + le séquestre donne un prix à l'épingle ; le dépôt de bail est remboursable, ce ne sont pas des frais de DA |
| A7 | Panne du client en cours de session | le mineur règle unilatéralement après la fenêtre, selon la répartition tarif / remboursement de R12.1d ; une panne n'est pas une exception et ne coûte rien de plus |
| A8 | Compromission du compte propriétaire (au-delà des plafonds du délégué) | récupération sociale par un ensemble de gardiens + rotation de la clé du propriétaire sous verrou temporel (pallet-account-recovery ; câblage [GAP]) |
| A9 | Contenus hostiles visant la pile logicielle du mineur | l'isolation TEE est le (seul) confinement, là où elle existe ; l'assainissement des entrées n'est pas spécifié [GAP] |
| A10 | Fragmentation en canaux de poussière | nombre borné par le plafond de réservations par identité ; économie du séquestre minimal : E.23 |

<small>Morceau 102 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 13.6 Éditeur

| ID | Défaillance | Réponse du protocole |
| --- | --- | --- |
| P1 | Bail échu | en usage : le service continue tant que l'épingle tient ; au repos : élagage après la grâce (dépôt remboursé en entier) ; n'importe qui peut appeler top_up_lease gratuitement ; un nouveau téléversement reproduit la racine |
| P2 | Poids malveillants (empoisonnés / à porte dérobée) | [OOS] — la chaîne prouve quel modèle a tourné, non qu'il est bon ; curation et réputation non définies |
| P3 | Squat de métadonnées (racine correcte, nom trompeur) | provenance de la chaîne d'approvisionnement (TUF + journal de transparence + in-toto + espaces de noms d'éditeurs vérifiés ; câblage [GAP]) |
| P4 | Violation de licence | [OOS] — relève du droit, non du protocole |

#### 13.7 Infrastructure hors chaîne

| ID | Défaillance | Réponse du protocole |
| --- | --- | --- |
| I1 | Interception (MITM) RA-TLS sur le transport de session | canal lié à la clé d'enclave issue de open_channel ; par construction |
| I2 | Censure de la mise en relation / de la découverte | issues de secours en chaîne force_open + force_settle ; couche de réputation à venir |
| I3 | Ancien chemin de rapport d'attestation par tâche (HTTP hébergé par le mineur) | solution de repli derrière un drapeau de fonctionnalité, désactivée par défaut ; supprimée après le test de bout en bout (e2e) de la récupération en DA |

#### Justification et sources (non normatif)

Provenance : `D-0430` (matrice d'état dégradé), `D-0409`/`D-0420` (confiscation), `D-0416` (rotation),
`D-0424` (qualité pour agir en litige), `D-0426` (points de contrôle). Fondements :
da-loss-beyond-k-dispute-default.md,
validator-attestation-outage-degraded-mode.md,
session-migration-semantics.md,
session-discovery-reputation.md,
decentralized-inference-project-scan-2026-07.md (tour d'horizon de juillet 2026 ; lacunes sur la découverte et les offres, l'étiquette de confidentialité et le multi-mineur). Position sur le blocage de la finalité :
`docs/plans/FINALITY_STALL_STANCE.md`. Formel :
`SettlementOrdering.lean`,
`reference_account_recovery.qnt`,
`studio-specs/reference-settlement-degraded-window/reference_settlement_degraded_window.qnt`. État :
annexe H.

<small>Morceau 103 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### 14. Gouvernance et mises à niveau du protocole

La gouvernance est OpenGov : `pallet_referenda`, `pallet_conviction_voting`, des `Origins` sur mesure,
`pallet_scheduler` + `pallet_preimage` (entrée en vigueur, verrou temporel, stockage des gros appels), `pallet_treasury`,
`pallet_multisig`, `pallet_proxy` (avec un filtre `Governance`). Dispositifs d'urgence : `pallet_emergency_override`
(root uniquement, `emergency_override_timelock` = 72 h,
`emergency_override_cooldown` = 7 j) et `pallet_emergency_pause`
(disjoncteur granulaire, par pallet ou global, à expiration automatique).

#### 14.1 Exigences

- **R14.1 — Piste de mise à niveau du protocole.** La piste de production `protocol_upgrade` (Root) **DOIT** acheminer
`RawOrigin::Root`, afin qu'un référendum puisse exécuter `set_code` ou tout appel `EnsureRoot`. L'approbation **DOIT** être
fixe, `protocol_upgrade_approval` = 67 % (2/3 BFT) ; le soutien **DOIT**
atteindre le plancher de participation `protocol_upgrade_support_floor`
(linéaire, 50 % → 15 % de `ActiveIssuance`) ; l'entrée en vigueur **DOIT** être soumise à un verrou temporel de
`protocol_upgrade_enactment_timelock` = 14 j, par le
Scheduler. La période de décision, les phases de préparation et de confirmation et le dépôt de décision relèvent de E.9.

- **R14.2 — Porte de soumission d'amorçage.** Jusqu'à la première division par deux (bloc 63 072 000), la soumission des FIP
de protocole **DOIT** appartenir à la seule FLOP Foundation (`EnsureFoundationProtocolSubmit`) — **un contrôle de la
soumission, non du vote** ; l'approbation, le soutien et le verrou temporel s'appliquent toujours. La porte s'éteint à cette frontière.

- **R14.3 — Retrait de sudo.** La gouvernance n'est pas « en service » tant que chaque emplacement `EnsureRoot` n'est pas atteignable par une
origine de gouvernance **et** que `pallet_sudo` n'est pas neutralisé (`remove_key`) et absent du runtime
de production. C'est une propriété du code de runtime approuvé, non un invariant face à un futur remplacement par `set_code`
sous Root.

- **R14.4 — Frontière d'entrée en vigueur.** Un changement sans fork (`set_code` du WASM en chaîne) **DOIT** suivre la
discipline de compatibilité du stockage (incrément de `spec_version` + `try-runtime`). Un changement coordonné (moteur
de consensus, fonctions hôtes, P2P, gadget de finalité) ne peut pas entrer en vigueur par un appel de runtime : la gouvernance
*autorise*, une version du binaire de nœud active à une hauteur de bloc servant d'échéance de mise à niveau.

- **R14.5 — Enveloppe de sûreté du runtime en vigueur.** Les appels de mise à jour de paramètres exposés par le runtime approuvé
**NE DOIVENT PAS** sortir de l'enveloppe de sûreté (approbation ≥67 %, quorum ≥15 %, verrou temporel ≥14 j,
plancher de mise en jeu ≥ `validator_min_stake` (1 200 000 FLOP), pas d'auto-désactivation ;
le modèle formel de `reference_governance.qnt` et `Governance.lean` l'exprime par 1200 en unités de
1 000 FLOP) ; chacune de ces entrées en vigueur **DOIT** être limitée en amplitude (`governance_param_max_step_pct`). Ces
gardes et leur modèle formel ne contraignent pas un code de remplacement arbitraire exécuté par `set_code`
sous Root. La sûreté d'un remplacement de runtime à l'autre dépend de la revue, de l'approbation des votants et de la gouvernance sociale ;
l'hypothèse du code approuvé relève de E.50.

- **R14.6 — Disjoncteur.** Un ensemble protégé codé en dur (consensus et inhérents, Scheduler/Preimage,
vote de gouvernance, le disjoncteur lui-même, Sudo) **NE DOIT PAS** pouvoir être mis en pause ; les pauses **DOIVENT** expirer automatiquement.
Après le retrait de sudo, l'origine de mise en pause **DOIT** rester rapide (une multisignature d'exploitation, non la piste à verrou temporel), avec une
origine de reprise distincte.

<small>Morceau 104 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 14.2 Liaison aux FIP

Un FIP est un document de conception numéroté, hors chaîne. En chaîne, un référendum `protocol_upgrade` s'y lie par
`referenda.set_metadata` (une empreinte `Preimage` du texte du FIP) ; aucune métadonnée de FIP structurée en chaîne n'est
exigée.

#### Justification et sources (non normatif)

Provenance : `D-015` (67 % + dispositifs d'urgence), `D-0415` (adoption d'OpenGov, en remplacement du pallet de FIP sur mesure
SPEC-024), `D-0425` (porte de soumission de la Foundation jusqu'à la première division par deux), `D-0501` (périmètre du runtime en vigueur et
hypothèse du code approuvé). Découpage du travail :
`docs/plans/GOVERNANCE_ACTIVATION_PLAN.md`. Formel :
`FlopSpecs/Governance.lean` (`GovernanceTransition`),
`reference_governance.qnt`. Ces témoins quantifient sur
les mises à jour permises modélisées, non sur un bytecode de remplacement arbitraire. Éléments de revue :
prepublication-evidence.md. Ouverts : E.9 (grandeurs des pistes), E.50
(périmètre des mises à niveau arbitraires).
État : annexe H.

### 15. Validateurs — intégration, devoirs, sélection et rotation

Les validateurs sont le socle de sécurité mis en jeu : chacun produit des blocs (BABE), les finalise (AlephBFT), atteste
les preuves des mineurs (§3.6), arbitre les verdicts des contrôleurs (§3.5) et héberge la couche DA souveraine (§5.3).
Pallet `pallet_validators` ; porte du comité `hp_consensus::select_committee`.

#### 15.1 Rôles

Un validateur sécurise le consensus et, dans le cadre de ce rôle, vérifie et cosigne les attestations des mineurs et
les verdicts des contrôleurs par un quorum BFT. Une fonction de validateur **NE DOIT PAS** exiger d'exécuter de l'inférence,
de produire des preuves PoI ni de posséder un GPU ou un TEE : l'éligibilité au comité tient à la vivacité de la vérification (§15.4),
et la réexécution est un devoir de contrôleur (§3.5). Les validateurs ne sont pas des mineurs — un compte de validateur **PEUT** aussi
s'enregistrer comme mineur, mais l'activité de mineur ne confère aucune éligibilité de validateur.

<small>Morceau 105 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 15.2 Intégration (normatif)

L'enregistrement est autosigné et sans permission au-dessus du plancher de mise en jeu. `register` engage au moins
`effective_minimum_stake()` comme mise en jeu propre et place le validateur dans `ValidatorQueue`, **non** directement dans
`ActiveValidators` — un siège ne s'obtient que par la resélection à chaque session (§15.5).

| Exigence | Règle |
| --- | --- |
| Mise en jeu propre | ≥ effective_minimum_stake() = max(MinimumValidatorStake, ValueCoupledStakeFloor) ; valeur de base MinimumValidatorStake = validator_min_stake = 1 200 000 FLOP, fixe (R15.2a) |
| Mise en jeu de rang | seule la mise en jeu propre engagée de l'opérateur compte pour le rang et le plancher sur les réseaux de production ; les cautions parrainées de D-0528 gardent leur sens sur le devnet et le testnet |
| Ratio de mise en jeu propre | la mise en jeu de l'opérateur est uniquement de la mise en jeu propre (délégation par des tiers interdite ; l'ancien MinSelfStakeRatio ≥ 20 % ne s'applique que si le soutien parrainé de E.32 est activé) |
| Emplacements par entité | ≤ 5 (MaxSlotsPerEntity) |
| Hors liste noire | les comptes mis sur liste noire pour fraude NE DOIVENT PAS se réenregistrer |
| Vivacité de la vérification (comité) | dernière tâche de vérification acceptée (R15.4c ; LastVerifiedWork) dans WorkRecencyWindow = 86 400 blocs (24 h) ; sinon actif mais hors du comité PoI |

- **R15.2a — Plancher fixe.** La valeur de base `MinimumValidatorStake` **NE DOIT PAS** varier avec le temps. Seul
`force_set_minimum_stake` la modifie ; cet appel et `set_value_coupled_floor` **DOIVENT** rester dans la limite de 1 % de la
`total_issuance` courante.

Les mises en jeu des validateurs et des mineurs sont uniquement de la mise en jeu propre (§6.1) ; la délégation par des tiers (les anciennes
bornes du type `max_delegators_per_miner` et la commission d'opérateur) est
abandonnée.

Là où le soutien parrainé, ancien ou de testnet (E.32), est activé dans le runtime, `MinSelfStakeRatio` (20 %)
borne le soutien admis à quatre fois la mise en jeu propre enregistrée. Comme l'enregistrement engage exactement le
minimum effectif, un solde libre excédentaire n'augmente pas cette capacité, et le contrôle d'admission ne
préserve pas ce ratio après qu'une confiscation a réduit la mise en jeu propre (annexe H).

Là où `sponsored_self_stake_enabled` est vrai, le principal parrainé
actif compte aussi pour le plancher de mise en jeu propre lors de la promotion depuis la file et de `rejoin` (R6.1a), et un parrain
peut enregistrer un validateur qui ne détient aucun solde. La délégation native ne compte toujours que la mise en jeu détenue par
l'opérateur : un validateur entièrement parrainé n'en accepte donc aucune.

<small>Morceau 106 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 15.3 Devoirs et intensité en ressources

| Devoir | Coût | Appliqué par |
| --- | --- | --- |
| Production de blocs BABE | CPU léger ; diffusion (gossip) sensible à la latence | récompenses + confiscation Liveness (V1) |
| Vote de finalité AlephBFT | CPU léger ; diffusion des votes BFT en O(comité) | part de récompense + confiscation Equivocation (V2) |
| Attestation des validateurs (vérifier le rapport d'attestation TEE → cosigner) | vérification DCAP/dstack (CPU léger + récupération des données d'appui) | quorum 2/3 (§3.6) ; attestation sélective [GAP] O3 |
| Stockage et service de la DA du protocole (§5.3) | Reed–Solomon de rendement ½ (R=6, k=3+3) ; bande passante de l'ordre du Go | audits « servir ou être confisqué » ; financé par la part de récompense, pas de frais par octet |
| Audits de récupérabilité / de tâches fantômes | léger (réponse connue) | liaison à la possession (V3/V10) |
| Tâches de vérification — attester, cosigner les quorums, répondre aux audits (vivacité du comité, R15.4c) | CPU léger | sort du comité faute de tâche acceptée dans WorkRecencyWindow |
| Réexécution échantillonnée (rejeu du préremplissage TOPLOC) | pas un devoir de validateur — voie des contrôleurs (R3.5d) | le validateur vérifie et cosigne le verdict |
| Arbitrage / inclusion des litiges | léger | censure [GAP] V6 |

La seule jambe lourde est le stockage et le service de la DA ; aucun devoir de validateur n'exige de GPU ni de TEE. Un validateur de production
**DEVRAIT** prévoir ce profil de référence : 8 cœurs physiques à
≥3,4 GHz, SMT désactivé, 32 Go de RAM ECC, 4 To de NVMe de classe entreprise (état de la chaîne plus garde de la DA selon la rétention
du §5.3) et un lien symétrique de 1 Gbit/s sans plafond de volume — la référence d'un nœud de classe AlephBFT, plus le stockage.

Le placement est une question qui se pose à l'échelle de l'ensemble, non machine par machine : comme R2.3 compte des **sièges** byzantins, les
règles de domaine de défaillance suivantes s'appliquent aux validateurs de production — une clé de session par machine, pas de
basculement à clé partagée, et aucun ASN d'hébergement, aucune agglomération
ni aucun groupe d'exploitation ne détenant autant de validateurs éligibles que les sièges byzantins qui rompent `3f < n`
(R2.3) pour la taille réalisée du comité — 34 pour un comité de 100 sièges — parce que les sièges n'excèdent jamais les
identités. Un plafond plus strict de 10 % par domaine, sur le nombre d'identités et sur la mise en jeu, est proposé dans D-0507
(en attente).

<small>Morceau 107 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 15.4 Sélection — le comité conditionné à la PoI

- **R15.4a.** Le comité de finalité **DOIT** être tiré en filtrant `ActiveValidators` pour ne garder que les sièges qui satisfont
`effective_minimum_stake()`, une tâche de vérification récemment acceptée (R15.4c) **et** le prédicat de vivacité
de session (R15.4d) (mise en jeu, vivacité de la vérification et vivacité de session — sous-preuves 1 et 3 du §2.3), puis
en échantillonnant `finality_committee_size` = 100 sièges distincts,
**uniformément et sans remise**, à partir de la graine de R15.4b ; la mise en jeu **NE DOIT PAS** pondérer le tirage. `pallet_aleph` prend un instantané de ce comité à chaque session
(`AlephEpochBlocks` = 900 blocs ; quatre sessions par époque BABE de production) et expose `authorities()` à
`finality-aleph`. Le prédicat de sélection utilise l'ensemble actif, la mise en jeu et la récence au moment de l'échantillonnage ; il
n'affirme pas que ces entrées restent inchangées pendant toute la durée de vie du comité enregistré.

- **R15.4b.** La graine d'échantillonnage **DOIT** être l'empreinte des sorties VRF par bloc de BABE, dans l'ordre des blocs,
des `k` blocs de `(B − δ − k, B − δ]`, où `B` est la frontière de session,
`δ` est `committee_seed_lookahead_blocks` et `k` est
`committee_seed_window_blocks`. Les deux **DOIVENT** être positifs et
`δ + k` **NE DOIT PAS** dépasser `AlephEpochBlocks`. L'accumulateur **DOIT** être remis à zéro avant le premier
bloc inclus et intégrer les sorties disponibles lors de la finalisation des blocs, après BABE, à l'aide des
préimages de comité de l'annexe F.1 ; les créneaux simples **NE DOIVENT PAS** réutiliser
la sortie antérieure conservée par BABE. Il **DOIT** être gelé après `B − δ` et jusqu'à la frontière, et la graine du
tirage **DOIT** utiliser la définition v2 de l'annexe F.1. Si aucun bloc de la fenêtre ne porte de sortie VRF,
le runtime **DOIT** utiliser le repli v1 de l'annexe F.1 sur l'aléa d'époque, avertir et émettre
`CommitteeSeedFallback`. Pour une fenêtre entièrement pourvue de VRF, l'anticipation publique est de `δ` blocs ;
des créneaux simples plus anciens ou une fenêtre vide peuvent l'allonger. Un auteur qui détient tous les créneaux contributeurs
peut connaître la graine plus tôt, et un auteur de la fenêtre peut retenir son bloc pour relancer le tirage : cela
ne prouve donc pas, à soi seul, l'impossibilité de biaiser. Les valeurs provisoires de `δ` et de `k` restent E.58 ;
un `δ` positif permet à la capture d'être finalisée avant la rotation à `on_initialize(B)`. L'analyse de l'influence sur la graine et des
tirages répétés relève de E.42.

<small>Morceau 108 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- **R15.4c — Vivacité de la vérification.** Le signal de récence d'un validateur (`LastVerifiedWork`) **DOIT** n'être
rafraîchi que par une tâche de vérification **acceptée** en chaîne : (a) être signataire d'un lot d'attestation
de validateurs accepté (R3.6b) ; (b) être signataire d'un quorum accepté de discordance TOPLOC ou de
levée d'escalade (R3.5d, §12.1) ; (c) une réponse acceptée à un audit de récupérabilité de la DA (R5.3b) ;
(d) une ouverture de litige acceptée, faite par un validateur (R12.1f) ; (e) une réponse correcte à un
**défi de vérification à réponse connue** émis par le protocole — le schéma des tâches fantômes du §8.1 appliqué à la vérification : un
jeu d'essai choisi par VRF (un lot d'attestation ou une ouverture DA d'un blob de vivacité semé par le protocole) dont
la chaîne détient déjà le verdict attendu. Chaque signataire d'un lot ou d'un quorum accepté **DOIT** être
crédité. Le crédit de prouveur (`OnProofVerified`) **NE DOIT PAS** le rafraîchir. Le signal est récent s'il date de moins de
`WorkRecencyWindow` = 86 400 blocs. Comme (a)–(d) n'existent que lorsqu'il y a du trafic, le protocole
**DOIT** émettre pour chaque validateur actif au moins un défi (e) par fenêtre, depuis l'initialisation du bloc
et non depuis une origine privilégiée, avec une échéance de réponse antérieure à l'expiration de la récence
courante du validateur, afin qu'un validateur honnête sur une chaîne calme ou toute neuve ne puisse pas être écarté par simple vieillissement. Le câblage de la porte relève de E.52.

- **R15.4d — Vivacité de session.** Un siège n'est disponible pour le tirage d'une session que si l'état finalisé montre, pour
la session précédente, un battement de cœur de session accepté, signé avec la clé de session enregistrée du siège,
et — si le siège faisait partie du comité de cette session — une participation à la finalité de cette session.
La participation **DOIT** compter lorsque le siège figure dans l'ensemble des signataires d'une justification de finalité de
cette session, **ou** lorsqu'il soumet, pendant la session ou dans une fenêtre de grâce après elle, sa propre signature de
finalité sur un bloc de cette session, vérifiée en chaîne avec sa clé de session. La seule absence des
justifications publiées **NE DOIT PAS** compter comme une non-participation, parce qu'une justification est
n'importe quel sous-ensemble de plus des deux tiers choisi par l'agrégateur, qui n'a pas à inclure toutes les signatures
disponibles. Un siège qui ne satisfait pas
le prédicat conserve son siège dans l'ensemble actif, ses créneaux BABE et ses devoirs de DA ; il est seulement exclu du prochain
tirage, jusqu'à ce qu'il le satisfasse de nouveau.

<small>Morceau 109 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

Si le vivier éligible compte moins de 100 identités, la sélection **DOIT** suivre le profil ratifié de taille minimale sûre
et d'amorçage de E.42 avant toute prétention de conformité. Une borne de capture pour `N=100` ne s'applique pas à un
comité réalisé plus petit, et le travail payé n'établit pas à lui seul un comportement honnête dans le consensus.

- **R15.4e — Pas de porte par score.** Le score de performance composite
(`performance_score_weights`) **NE DOIT PAS** conditionner l'attribution des sièges ni
l'éligibilité au comité ; les prédicats objectifs de SLA de R15.5c le remplacent.

En attente
de ratification (registre des décisions v0.5) :
D-0509 alignerait
la session de comité de 900 blocs sur l'époque BABE.

#### 15.5 Resélection et taille de l'ensemble

L'ensemble actif est resélectionné à chaque frontière de session de comité (`AlephEpochBlocks`) ; il n'y a ni
intervalle de rotation fixe ni rotation forcée.

- **R15.5 — Resélection par rang de mise en jeu.** À chaque frontière de session, l'ensemble actif **DOIT** être formé des
`validator_active_set_cap` validateurs éligibles ayant la plus forte mise en jeu
propre engagée (mise en jeu de rang du §15.2), où éligible signifie : mise en jeu propre engagée ≥ `effective_minimum_stake()`,
SLA satisfait (R15.5c), ni mis à l'écart ni sur liste noire, et une clé de session Aleph enregistrée. Chaque compte de validateur
enregistré **DOIT** occuper au plus un siège ; les sièges sont égaux et ne portent aucun poids de mise en jeu au-dessus du
plancher : la mise en jeu propre engagée au-delà n'influe donc que sur la sélection des sièges parmi les validateurs éligibles,
jamais sur la part de récompense (R9.5). Les égalités **DOIVENT** être tranchées en faveur de l'enregistrement le plus ancien. Il n'y a pas de rotation forcée : un validateur en siège **DOIT** conserver son siège, sauf s'il
subit une surenchère, manque à son SLA, est confisqué sous le plancher ou sort ; un candidat **DOIT** ne remplacer le titulaire le moins bien classé que si
sa mise en jeu propre engagée vaut au moins `(1 + h)` fois celle du titulaire, et le nombre de sièges qui
changent de main par surenchère dans une même session **NE DOIT PAS** dépasser un plafond par session (`h` et ce plafond sont des valeurs provisoires relevant de E.59, sans prétention de conformité sur leurs valeurs). La resélection
**DOIT** préserver au moins
`validator_min_active_validators` = 4 sièges actifs
(`deregister`, `jail` et l'exclusion **DOIVENT** de même rejeter un retrait au plancher ou en dessous, et une
confiscation pour faute prouvée au plancher **DOIT** confisquer la mise en jeu (transférée à la Foundation selon R9.10) et
mettre sur liste noire immédiatement, tout en différant le retrait du siège jusqu'à ce que la resélection puisse remplacer le siège ou réduire l'ensemble ;
voir E.56).

<small>Morceau 110 — traduit à la main, sans achat.</small>

- **R15.5b.** L'ensemble actif **NE DOIT PAS** dépasser
`validator_active_set_cap` = **1 000**. `register` fait entrer dans
`ValidatorQueue`, jamais directement dans l'ensemble actif ; la resélection et le rétablissement direct par `un_jail`
**NE DOIVENT** faire entrer dans `ActiveValidators` que tant qu'un siège est libre, ou par surenchère selon R15.5 : le plafond
borne donc `ActiveValidators`, jamais l'enregistrement. Les validateurs en file détiennent une mise en jeu et peuvent faire un travail utile ;
ils ne sont pas éligibles à la finalité tant qu'ils n'ont pas de siège.

- **R15.5c — SLA de siège.** L'éligibilité d'un siège **DOIT** être décidée par fenêtre de SLA, à partir de preuves en chaîne lues
dans l'état finalisé, et **NE DOIT PAS** dépendre d'un score ou d'un chiffre d'indisponibilité fourni par root. Les
prédicats sont : la production de blocs BABE, rapportée à la part de créneaux attendue du siège ; la participation à la finalité
dans les sessions de comité où le siège a siégé, d'après les ensembles de signataires des justifications ou les signatures de
finalité soumises par le siège lui-même (R15.4d) ; le battement de cœur par session ; les réponses aux audits DA et les obligations de réparation (R5.3b) ; et la tâche de vérification
(R15.4c). Une fenêtre en échec **DOIT** faire perdre la part de récompense de cette fenêtre (R9.5) ; des échecs répétés **DOIVENT**
mettre le siège à l'écart, et une mise à l'écart prolongée **DOIT** déclencher sa sortie de mise en jeu (R15.7b). Les seuils, les nombres
et les durées des échelons, la destination des sommes perdues, et les paliers de mode dégradé qui durcissent l'exclusion et freinent les nouvelles
admissions en DA et en stockage payant quand l'ensemble disponible se rapproche de la taille du comité, sont des valeurs provisoires
relevant de E.59, sans prétention de conformité sur leurs valeurs.

- **R15.5d — Complément sur place.** Un validateur enregistré ou en siège **DOIT** pouvoir ajouter de la mise en jeu propre
engagée sans se réenregistrer, afin de défendre son rang et de satisfaire un plancher couplé à la valeur qui aurait été relevé.

**Taille de l'ensemble.** L'ensemble actif est plafonné à **1 000** ; le **comité de finalisation est de 100** (§15.4), tiré
uniformément parmi les sièges disponibles de l'ensemble actif : ce sont donc deux bornes distinctes (200 en attente de E.58).
Selon D-0526 (qui résout E.41 par l'option (a)), chaque validateur actif (jusqu'à 1 000) est une autorité de production de blocs
BABE (`MAX_ACTIVE_VALIDATORS` = `MaxAuthorities` = 1 000), tandis que la finalité AlephBFT
s'évalue strictement au sein du comité PoI. La taille effective de l'ensemble sous le plafond est régie par la porte de mise en
jeu, le SLA et la garde d'ensemble minimal du runtime
(`validator_min_active_validators` = 4). Le rapport entre ce plancher du runtime
et la cohorte de lancement, la prémisse de sûreté du comité et la politique « sauter ou tronquer » relève de E.56.

<small>Morceau 111 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

La composition du premier ensemble actif à la genèse du mainnet (classement d'après-testnet par vivacité de la vérification,
déclaration de placement, plafond de 10 % par domaine) est une proposition en attente de ratification :
D-0507.
D-0539 remplace les paramètres de rotation
(`validator_rotation_interval_blocks`,
`validators_to_eject`,
`validators_to_promote`,
`validator_rotation_churn_percent`,
`validator_min_scored_samples`,
`ejection_cooldown_blocks`) ainsi que la proposition en attente
D-0508 ;
ils restent dans le runtime jusqu'à ce que la resélection par session remplace `do_rotate`.

#### 15.6 Le validateur tout au long du cycle de vie d'une session

L'inférence est diffusée hors chaîne : la validation ordinaire ne réexécute donc pas chaque tour d'inférence. Le règlement
effectue tout de même un travail proportionnel aux tours, aux signatures et aux chemins de Merkle soumis, et les audits échantillonnés ajoutent
une réexécution hors chaîne par la voie des contrôleurs (R3.5d), jamais par le validateur lui-même. Points d'intervention du validateur :

| Étape de la session | Action du validateur |
| --- | --- |
| open_channel / force_open | l'auteur inclut la transaction ; la DataRef éphémère de la transcription est liée au moment de force_settle (R1.2a, R12.1f, G.1) |
| attente de force_ack | AckWindow ; le mineur ratifie sa clé d'enclave, ou l'agent récupère le séquestre (expire_force_open) |
| tours diffusés (hors chaîne) | aucune — l'enclave signe les feuilles ; l'agent cosigne le reçu |
| settle / force_settle | le reçu cosigné par l'agent autorise le paiement privé, sans crédit de travail public (R11.2b) ; force_settle ouvre une fenêtre de contestation pendant laquelle les validateurs vérifient et cosignent (2/3) un verdict de discordance TOPLOC / de racine mesurée venu de la voie des contrôleurs (R3.5d) → confiscation pour fraude ; la reprise sur canal clos reste ouverte (E.44) |
| litige (fraude uniquement) | qualité pour agir = l'agent de la session (son propre canal) + les validateurs actifs (tout canal) ; arbitrer la bissection ; le « servir ou être confisqué » de la DA fournit la feuille contestée ; absence de réponse → verdict de fraude + confiscation |

**Deux cosignatures distinctes :** (a) le **quorum d'attestation BFT des validateurs** cosigne une preuve pour le crédit
de `G_n` sur le rail direct ; (b) l'**agent** cosigne le reçu de chaque tour et le reçu de règlement.
Seule (a) est un devoir de validateur ; toute réexécution derrière l'une ou l'autre relève de la voie des contrôleurs (R3.5d). Le choix du mineur et
du modèle est **piloté par l'agent** (`open_channel` désigne le mineur et épingle `model_hash`) ; il n'y a
pas d'ordonnanceur en chaîne.

<small>Morceau 112 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### 15.7 Confiscation et rétablissement

`pallet_validators` est l'unique autorité de sanction (tableau du §11.3) ; toute garantie confisquée est transférée
à 100 % à `FLOPFoundationAccount`, sans brûlage (§9.3 R9.10). Fraude (Collusion / EvidenceForgery /
TeeAttestationFailure) = confiscation de 100 % + exclusion + liste noire. L'équivoque suit la courbe corrélée,
comptée en sièges de comité : une infraction isolée confisque 50 %, rend les 50 % restants après 180 j, exclut le
validateur, qui peut de nouveau mettre en jeu ; une équivoque corrélée ≥⅓ confisque 100 %, exclut et met sur liste noire.
Liveness = 1 % + mise à l'écart ; indisponibilité prolongée = 5 % + exclusion (valeurs en attente de E.61, preuves selon R15.5c).

- **R15.7a — Registre de caution.** Chaque validateur **DOIT** porter `bonded` (confiscable, compte pour le rang et le
plancher), `locked ≤ bonded` (l'attribution Validator non acquise de R8.7, plus chaque tranche de récompense engagée de
R9.13, chacune se débloquant linéairement sur
`validator_unlock_duration_blocks`), et une file de sortie de mise en jeu.
Le déblocage **NE DOIT PAS** modifier `bonded`. Tant que le validateur est en siège ou en file, `unbond(x)` **DOIT** être refusé, sauf si
`x + max(locked, effective_minimum_stake()) ≤ bonded` ; après la sortie, seul `locked` contraint. Le reste
verrouillé d'un validateur sorti **DOIT** continuer de s'acquérir selon le calendrier et **DOIT** rester confiscable pour les
infractions commises pendant qu'il détenait un siège. Une implémentation **PEUT** libérer plus tard que le calendrier linéaire
par tranche (par exemple en fusionnant les tranches sur la fin la plus tardive), mais **NE DOIT PAS** libérer plus tôt.

- **R15.7b — Sortie de mise en jeu.** La mise en jeu propre d'un validateur **DOIT** ne quitter la caution que par
`validator_unbonding_blocks` = 21 j de sortie de mise en jeu, mesurés sur la
tête finalisée, avec un verrou de confiscation tant qu'une session, un litige ou un audit est ouvert (D-0419) ; `deregister`,
l'exclusion par confiscation et l'exclusion pour indisponibilité **DOIVENT** lancer la sortie de mise en jeu plutôt que dégeler la caution. Les soldes en cours de sortie **DOIVENT** rester
confiscables. Ce délai dépasse la rétention DA `W` de 14 j, et sa composition avec le cycle de vie complet
d'un litige relève de E.57.

- **R15.7c — Ordre de confiscation.** Une confiscation **DOIT** être imputée d'abord sur `locked` (et, en son sein, sur le principal
encore gelé de l'attribution selon R8.8), puis sur le reste de `bonded`, puis sur les soldes en cours de sortie, et
**NE DOIT PAS** dépasser la somme des trois.

<small>Morceau 113 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### Justification et sources (non normatif)

Provenance : `D-0539` (plancher fixe, sièges égaux classés par mise en jeu, comité uniforme de sièges disponibles, caution de récompense,
déblocage linéaire, sortie de mise en jeu et ordre de confiscation ; remplace la rotation de D-0416 et la croissance de 9 %/an de D-012,
dont les paramètres `validator_growth_numerator`, `validator_growth_denominator` et
`finality_committee_premium_weight_ppm` sont abandonnés en attendant de quitter le runtime), `D-0408` (système unique
de mise en jeu des validateurs), `D-0413` (plancher couplé à la valeur), `D-0437` (plafond de l'ensemble actif), `D-0409` (classes de fraude à taux fixe), `D-0419`
(verrou de confiscation à la sortie de mise en jeu), `D-0420` (équivoque corrélée), `D-0501` (prémisse des sièges et périmètre du
crédit coopératif), `D-0439` (vivacité de la vérification ; validateur de classe CPU), `D-0529` (acheminement des confiscations sans brûlage vers
`FLOPFoundationAccount`), `D-0530` (mise en jeu propre de l'opérateur uniquement). Fondements :
validator-miner-hardware-costs.md (profil de référence du §2.1
et points de comparaison), validator-set-diversity.md (bornes de placement
comptées en sièges), miner-validator-economics.md,
da-sovereign-validator-design.md,
miner-capacity-stake-calibration.md,
r2-payment-channel-sessions.md,
session-work-verification-gap.md,
prepublication-evidence.md,
session-matching-orderbook-vs-agent-select.md.
Analyse d'adoption : proposal-validator-set-equal-seats.md
(capture en fonction de la taille du comité et de la part de mauvais sièges, borne de corruption, mode dégradé, et sa vérification en Lean).
Guide d'exploitation : `docs/onboarding/validator.md`. Formel :
`FlopSpecs/ValidatorSetV2.lean`,
`FlopSpecs/Sessions.lean`,
`studio-specs/reference-channel-settlement/reference_channel_settlement.qnt`. État :
annexe H.

### Annexe A — Référence des paramètres

Le tableau ci-dessous est **généré** à partir de `params/flop-protocol-params.yaml` (le contrat canonique vérifié par la machine ;
chaque valeur est reflétée dans le code du runtime, du SDK et de la simulation, et contrôlée par `scripts/check_params.py`).
On le régénère avec `uv run --script scripts/gen_param_table.py` ; toute dérive fait échouer `just verify-whitepaper`. Chaque
ligne porte l'ancre `#param-<name>`, et le texte renvoie à l'ancre générée correspondante. Ce tableau est la
seule liste faisant autorité pour les valeurs elles-mêmes.

Paramètres appliqués (`params/flop-protocol-params.yaml`) ; chaque valeur ci-dessous est reflétée dans le code et contrôlée par `scripts/check_params.py`. On peut renvoyer à un paramètre, n'importe où dans la spécification, par son ancre générée `#param-<name>`.

**Genèse**

<small>Morceau 114 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| genesis_supply | 4_400_000_000 FLOP | §9.3 | D-0440 | Offre totale de genèse (avant émission), fixée normativement par R9.7 (§9.3). |
| genesis_miner_airdrop | 1_200_000_000 FLOP | §9.3 | D-0438 | Composante « airdrop des mineurs » de l'offre de genèse (27,27 %). |
| genesis_validator_airdrop | 1_200_000_000 FLOP | §9.3 | D-0440 | Composante « airdrop des validateurs » de l'offre de genèse (27,27 %). |
| genesis_agent_airdrop | 1_200_000_000 FLOP | §9.3 | D-0438 | Composante « airdrop des agents » de l'offre de genèse (27,27 %). |
| genesis_reserve | 800_000_000 FLOP | §9.3 | D-0440 | Composante « réserve d'écosystème et d'incitations » de l'offre de genèse (18,18 %) — incitations pour les KOL, le parrainage et la croissance. |
| validator_min_stake | 1_200_000 FLOP | §9 | D-0440 | Plancher de base (MinimumValidatorStake) ; fixe selon D-0539, qui supprime l'ancienne croissance de 9 %/an. |
| airdrop_vesting_duration_blocks | 7_776_000 blocs | §8.2 | SPEC-022 | Calendrier provisoire du pallet : acquisition progressive linéaire des airdrops sur 90 jours, à un temps de bloc de 1 seconde, qui ne régit aucun niveau d'attribution ratifié (§8.2). |
| era_t_season_blocks | 7_776_000 blocs | §8.2 | D-0547 | Durée de la saison de l'ère T (testnet), valeur de configuration du testnet dont la valeur par défaut, qui est aussi le maximum, est de 7 776 000 blocs (90 j avec des blocs de 1 s) ; la gouvernance peut ratifier une hauteur d'instantané plus précoce, si bien qu'une saison peut être plus courte (yellowpaper §8.2 R8.5a). |

**Émission et récompenses**

<small>Morceau 115 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| initial_block_reward | 96 FLOP | §9 | D-008 | Récompense de bloc à la genèse (ère 0). |
| halving_interval_blocks | 63_072_000 blocs | §9 | | Nombre de blocs entre deux divisions par deux (~730 jours à 1 s/bloc). |
| max_halvings | 5 unités | §9 | D-0436 | Nombre de divisions par deux avant que la récompense n'atteigne définitivement son plancher. |
| floor_reward | 3 FLOP | §9 | D-0436 | Récompense perpétuelle par bloc après max_halvings (96 >> 5 = 3). |
| miner_share_ppt | 750 pour mille | §9 | D-0435 | Part des mineurs dans chaque récompense de bloc (75 % ; yellowpaper §9). |
| validator_share_ppt | 100 pour mille | §9 | | Part des validateurs dans chaque récompense de bloc (10 %). |
| agent_share_ppt | 100 pour mille | §9 | D-0435 | Part de ristourne des agents / courtiers dans chaque récompense de bloc (10 % ; yellowpaper §9). |
| staker_share_ppt | 50 pour mille | §9 | D-0435 | Part de la mise en jeu communautaire dans chaque récompense de bloc (5 % ; yellowpaper §9) — pool communautaire de mise en jeu verrouillé dans la durée, sur sept niveaux de durée de verrouillage, sans aucun risque de confiscation et sans délégation à un opérateur (D-0530), pour tous les participants à la mise en jeu de FLOP autres que les mineurs et les validateurs. |
| reward_distribution_period_blocks | 86_400 blocs | §9 | | Nombre de blocs entre deux distributions des récompenses de bloc (un jour avec des blocs de 1 s). |
| reward_payout_block_share_percent | 20 pour cent | §9 | D-0558 | Part maximale du poids d'un bloc que le versement paginé aux mineurs peut utiliser (D-0558, #5001). |
| gn_decay_factor_ppb | 1_000_000_000 ppb | §9 | | GnDecayFactor lu quand la clé est absente : 1,0, c'est-à-dire AUCUNE décroissance, si bien que la jambe des mineurs d'une période est répartie uniquement selon le G_n vérifié (décidé le 2026-10-01). |
| finality_committee_premium_weight_ppm | 1_100_000 ppm | §9.1 | D-0539 | [DEPRECATED — D-0539] Ancien poids de récompense du comité de finalité à l'intérieur du pool des validateurs de 10 % (1,1x le poids de base). |

**Subvention aux développeurs (distincte de la récompense de bloc)**

<small>Morceau 116 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| subsidy_per_block_per_recipient | 8 FLOP | §9 | D-0436 | Subvention par bloc de l'ÈRE 0 versée à CHACUN de FLOP Labs et de la FLOP Foundation (16 FLOP/bloc au total ; yellowpaper §9), en plus de la récompense de bloc de 96 FLOP. |
| subsidy_duration_blocks | 315_360_000 blocs | §9 | D-0436 | Bloc d'extinction de la subvention, exclu (~3650 jours = 10 ans = 5 × halving_interval_blocks), à partir duquel (now >= SubsidyEndBlock) on_initialize émet 0. |

**Mise en jeu et délégation**

<small>Morceau 117 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| min_miner_self_stake | 10_000 FLOP | §6.1 | | Mise en jeu propre minimale pour s'enregistrer comme mineur (anti-Sybil). |
| miner_commission_cap_percent | 20 pour cent | §6.1 | D-0530 | [DEPRECATED — D-0530] Ancienne commission maximale qu'un mineur pouvait facturer aux délégants (20 % ; yellowpaper §6.1). |
| miner_unbonding_blocks | 604_800 blocs | §6.1 | | Période de sortie de mise en jeu des mineurs (~7 jours à 1 s/bloc). |
| miner_capacity_stake_per_gflop | VFY / 30_240_000 FLOP par G_n d'exposition (arrondi à l'inférieur à 33 068 783 068 unités de base) | §6.1 | D-0541 | Taux de mise en jeu propre des mineurs proportionnelle à la capacité (LINÉAIRE, SANS PLAFOND — un plafond rendrait la fraude des plus gros mineurs rentable en espérance ; D-0418, ENG-8). required_self_stake = min_miner_self_stake + this * floor(B_p * miner_stake_revocation_latency_blocks * miner_stake_surge_multiplier_ppm / 1e6), où B_p est le plafond CALIBRÉ en G_n/s (G_n quotidien de hw-calibration / 86_400). |
| miner_stake_revocation_latency_blocks | 604_800 blocs | §6.1 | | Fenêtre de latence de révocation / de litige utilisée dans l'exposition de la mise en jeu des mineurs : la mise en jeu propre requise couvre plafond × cette fenêtre × stake_rate. |
| miner_stake_surge_multiplier_ppm | 1_250_000 ppm | §6.1 | | Multiplicateur de mise en jeu provisoire pour un plafond de rafale. 1_250_000 ppm = 1,25x la mise en jeu d'exposition tant qu'un plafond est encore soumis au cliquet de rafale ou d'audit. |
| calibration_min_verified_jobs | 64 tâches | §7.1 | D-0433 | Nombre minimal, selon D-0433, de tâches vérifiées indépendamment dans la rafale rapide d'entrée en service. |
| calibration_min_burst_blocks | 600 blocs | §7.1 | D-0433 | Durée minimale, selon D-0433, de la rafale d'entrée en service chronométrée par la chaîne (10 minutes avec des blocs de 1 s). yellowpaper §7.1. |
| calibration_min_utilization_ppm | 500_000 ppm | §7.1 | | Seuil d'utilisation soutenue pour l'acceptation d'une rafale. |
| calibration_provisional_discount_ppm | 900_000 ppm | §7.1 | | Réduction provisoire du niveau HARD appliquée aux plafonds de SKU attestés avant min(empirical_burst_cap, discounted_sku_ceiling). yellowpaper §7.1. |
| calibration_max_soft_cap_gn_per_sec | 10_000_000 G_n/s | §7.1 | D-0553 | Plafond d'un plafond de calibration effectif SOFT (non attesté), appliqué à l'acceptation et au renouvellement ; la migration v1 de hw-calibration écrête une fois les plafonds SOFT stockés. |
| channel_max_unconsented_session_blocks | 14_400 blocs | §7.1 | D-0543 | Plus longue fenêtre de SLA pour laquelle un simple open_channel (sans signature du mineur) peut réserver de la capacité de calibration : 4 h avec des blocs de 1 s. |

<small>Morceau 118 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| channel_unconsented_reservation_tariff | 41_335_978_835 unités de base (10^-18 FLOP) par G_n | §7.1 | D-0544 | Séquestre minimal par G_n réservé qu'un simple open_channel doit déposer : escrow >= reserved rate x max(window, 1) x this. |
| calibration_lease_blocks | 604_800 blocs | §7.2 | D-0433 | Bail renouvelable du plafond de calibration selon D-0433 (7 jours avec des blocs de 1 s). |
| calibration_renewal_min_verified_jobs | 8 tâches | §7.2 | D-0433 | Nombre minimal, selon D-0433, de canaris fantômes frais à usage unique pour le renouvellement rapide du plafond après un redémarrage, une mise hors ligne, ou de façon périodique. |
| calibration_renewal_max_age_blocks | 600 blocs | §7.2 | | Fenêtre maximale de renouvellement déclenchée par le mineur (10 minutes avec des blocs de 1 s). |
| calibration_min_recalibration_interval_blocks | 600 blocs | §7.1 | | Intervalle minimal entre deux calibrations initiales acceptées (10 minutes avec des blocs de 1 s), qui empêche le remplacement rapide du plafond et les boucles de nouvelles tentatives stratégiques. |
| calibration_max_gpu_inventory_entries | 16 SKU distincts | §7.1 | | Nombre maximal de SKU de GPU attestés distincts sur un même hôte de mineur. |
| miner_capacity_stake_sim_per_10_gflop | 0,1 FLOP par 10 GFLOP/s | §6.1 | D-0418 | Coefficient de caution de capacité du simulateur, sous la forme base + k * B_p de D-0418. |

**Bornes de temps des canaux de calcul**

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| timing_max_clock_skew_ms | 250 ms | §12.1 | | Décalage d'horloge maximal (en ms) toléré entre les horloges du mineur et de l'agent pour classer le temps en Eligible ou en Ambiguous. |
| timing_network_pad_ms | 100 ms | §12.1 | | Marge d'aller-retour réseau (en ms) ajoutée à la tolérance de décalage d'horloge lors de l'évaluation du temps d'un reçu. |

**Sessions / réservations de capacité (anti-abus A1)**

<small>Morceau 119 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| max_active_reservations_base | 400 unités | §12.2 | D-0540 | Nombre de base de réservations de capacité actives simultanées par identité d'agent. |
| escrow_per_reservation_slot | 50 FLOP | §12.2 | | Séquestre (en FLOP) qui donne droit à +1 emplacement de réservation active supplémentaire au-delà de la base. |
| fcu_blocks_per_day | 86_400 blocs | §12.5 | D-0434 | Jour UTC entier de D-0434, à la cadence cible de 1 seconde ; commande l'alignement des fenêtres à terme et la comptabilité de la vivacité. |
| fcu_acceptance_budget_ms | 100 ms | §12.5 | D-0538 | Politique de service ratifiée de D-0538, §12.5 ; l'implémentation reste inactive par défaut, dans l'attente de la qualification de production, du pilote et de l'économie. |
| fcu_accepted_chunk_max_ms | 1_000 ms | §12.5 | | Latence maximale d'achèvement d'un segment accepté, mesurée à partir de l'acceptation par le mineur, sous le profil vendu. |
| fcu_finality_freshness_ms | 10_000 ms | §12.5 | D-0538 | Politique de service ratifiée de D-0538, §12.5 ; l'implémentation reste inactive par défaut, dans l'attente de la qualification de production, du pilote et de l'économie. |
| fcu_timing_proof_grace_ms | 60_000 ms | §12.5 | D-0538 | Délai de grâce de la preuve de temps, ou fenêtre minimale de contestation après livraison, de D-0538, §12.5 ; les échéances de litige et de DA existantes, plus longues, restent contraignantes. |
| fcu_sla_challenge_ms | 86_400_000 ms | §12.5 | D-0538 | Délai de grâce de la preuve de temps, ou fenêtre minimale de contestation après livraison, de D-0538, §12.5 ; les échéances de litige et de DA existantes, plus longues, restent contraignantes. |
| fcu_delivery_series_count | 14 séries | §12.5 | | Les nouvelles offres primaires proposent des débuts de livraison de J+1 à J+14 du calendrier UTC, à 12:00 UTC. J est la date d'achat faisant autorité. |
| fcu_max_tenor | 2_592_000 blocs | §12.5 | D-0434 | Plafond de durée au lancement de D-0434 : 30 fois 86 400 blocs, soit 30 jours à la cadence cible. |
| model_registry_base_price_per_gn | VFY / 50_000_000 unités de base par G_n de référence (2e-8 FLOP) | §12.2 | D-0554 | Valeur de devnet-ts fixée par D-0554 (ratifiée le 2026-11-25), qui remplace la valeur de validation de 5e-7 FLOP de D-0533 : 20 FLOP par milliard de G_n, soit environ la moitié d'un prix public affiché de Qwen3-14B pour la combinaison d'agents mesurée, au taux de référence du FLOP sur devnet-ts. |
| fcu_min_gn | 2_500_000_000 G_n | §12.5 | D-0554 | Plancher de part de frais : transfer_forward_units plus ExtrinsicBaseWeight coûte 614 081 000 ref_time avec les 19 lectures et 4 écritures actuelles, pour TransactionPicosecondFee = 5e6 planck/unité : 0,003070405 FLOP. Avec la base BasePricePerGFLOP = 0,00000002 FLOP de D-0554, le minimum exact pour une part de frais de 1 pb est de 1 535 202 500 G_n. |

<small>Morceau 120 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| fcu_liveness_checks_per_day | 2 contrôles/jour | §12.5 | | Cadence structurelle d'observation par tâches fantômes, qui conserve la configuration de référence existante des FCU : deux contrôles par jour à la cadence cible. |
| fcu_missed_liveness_tolerance_ppm | 200_000 ppm | §12.5 | | Seuil structurel de contrôles manqués, qui conserve la configuration de référence existante des FCU (20 pour cent). |
| fcu_bond_grace | 86_400 blocs | §12.5 | D-0434 | Un jour à la cadence cible après la fin de la réservation, pour le séquestre de la caution, en accord avec l'échéance de règlement à J+1 de la section 2 de D-0434. |
| fcu_lot_fraction_ppm | 1_000_000 ppm | §12.5 | D-0434 | Lancement bilatéral de D-0434 : un détenteur doit prendre la réservation entière. |
| fcu_entropy_epoch_delay | 3 époques | §12.5 | | L'époque cible est fixée trois époques BABE après le scellement de l'enregistrement, ce qui préserve l'écart d'engagement TwoEpochsAgo. |
| fcu_entropy_execution_epochs | 2 époques | §12.5 | | Une enchère scellée peut entrer en révélation à son époque cible fixée ou à l'époque suivante. |
| fcu_entropy_history_epochs | 6 époques | §12.5 | | L'anneau d'entropie à six emplacements survit à toute fenêtre d'exécution de deux époques. |
| min_certificate_premium_ppm | 1_500_000 ppm | §12.2 | | Multiple de prix minimal (1_500_000 = 1,5x) par rapport au tarif par GFLOP du modèle, pour le règlement premium adossé à un certificat (#535). certificate_settle exige escrow >= price_per_gflop * aggregate_gn * multiple, de sorte qu'un travail prouvé de classe premium ne puisse pas payer un séquestre au tarif standard. |
| sampled_audit_alpha_ppm | 50_000 ppm | §3.5 | | α par défaut du mode de certificat à audit échantillonné (#628 / section 9.5 du format de certificat ; yellowpaper §3.5). 50_000 = 5 % des tours, sélectionnés après l'époque par la balise VRF ; 1_000_000 = audit complet. |
| sampled_audit_checkpoint_turns | 16 tours | §3.5 | | Intervalle C des points de contrôle KV pour le rejeu de l'audit échantillonné (#628). |
| audit_quantum_gn | 100_000_000 G_n | §12.2 | | #764, maîtrise du rayon d'impact : l'hôte de session / le contrôleur impose au moins un ticket d'audit par tranche de ce nombre de G_n de travail servi (quantum de valeur Q). |
| high_value_gn_threshold | 10_000_000 G_n | §12.2 | | #764, asymétrie : tout tour dont le G_n ≥ ce seuil est audité d'office (α effectif = 1 pour sa feuille), de sorte qu'un tour rare à fort G_n ne puisse pas passer sous le tirage de Bernoulli-α. DOIT rester ≤ audit_quantum_gn pour qu'aucun tour non audité ne remplisse un quantum à lui seul (TRIZ P4, asymétrie). |

**Mode sans échec en cas de blocage de la finalité (canal de calcul)**

<small>Morceau 121 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| finality_lag_warn | 30 blocs | §13.0 | | Retard de finalité au-dessus duquel le détecteur signale Lagging (alerte seulement ; les échéances cadencées par la finalité se suspendent d'elles-mêmes). |
| finality_freeze_threshold | 120 blocs | §13.0 | | Retard de finalité à partir duquel le canal passe en Stalled : les nouvelles ouvertures qui dépendent de la finalité sont rejetées à échec fermé (ensure_finality_open_allowed) ; les chemins additifs de complément et d'annulation restent ouverts. |
| max_finality_stall | 3_600 blocs | §13.0 | | Retard de finalité à partir duquel la chaîne est EscapeEligible (mode sans échec) : rétablir la finalité AlephBFT ou ratifier une reprise sur point de contrôle selon la procédure de hard fork. ~1 h avec des blocs de 1 s. |
| htlc_timelock_symmetry_safety_margin_percent | 20 pour cent | §10.1 | | Marge de sûreté minimale du HTLC sur la chaîne étrangère, en pourcentage de la durée étrangère, après conversion de celle-ci en blocs FLOP d'une seconde. |
| htlc_burn_share_ppt | 0 ppt | §13.0 | | Part d'une résolution de HTLC finalisée après expiration qui est brûlée avant le versement. |
| btc_block_time_flop_blocks | 600 blocs | §10.1 | | Intervalle moyen entre blocs de Bitcoin, exprimé en blocs FLOP d'une seconde. |

**Drapeau de sûreté du mode simulateur de la PoI (#297 CRIT-02 / RT-C02)**

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| poui_allow_simulator_mode | cfg!(feature = "volta") drapeau | | | #297 : AllowSimulatorMode conditionne le chemin de crédit du simulateur sans TEE ; il est dérivé de la fonctionnalité de devnet volta, pour que les runtimes de production soient à échec fermé. |
| paid_storage_enabled | cfg!(feature = "paid-storage-unratified") drapeau | §5.4 | | Porte, à la compilation, du pallet non ratifié de stockage payant pour les agents (yellowpaper §5.4, R5.4k). |

**Cautions d'enregistrement détenues par un parrain, D-0528 (devnet et testnet uniquement)**

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| sponsored_self_stake_enabled | cfg!(feature = "sponsored-self-stake") drapeau | | D-0528 | D-0528 : le principal parrainé actif compte pour la caution de capacité du mineur et pour le minimum effectif du validateur, et les parrains peuvent déposer la totalité de la caution d'enregistrement d'un opérateur (sponsor_register_miner / sponsor_register_validator). |

**Limite de fréquence des soumissions PoI**

<small>Morceau 122 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| poui_submission_window_blocks | 86_400 blocs | §1.2 | | Fenêtre, alignée sur les blocs, de la limite de fréquence des soumissions PoI (1 jour avec des blocs de 1 s). |
| poui_max_submissions_epoch | 10 unités | §1.2 | | Nombre maximal de soumissions par mineur dans chaque fenêtre poui_submission_window_blocks alignée sur les blocs. |

**Gouverneur F2 côté offre (désactivé par défaut ; réglable par la gouvernance)**

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| governor_default_enabled | false booléen | §9 | | Valeur par défaut maîtresse des deux amortisseurs du gouverneur — désactivé à la genèse (assurance, armée par la gouvernance). |
| governor_emission_damping_util_floor | 0,3 fraction | §9 | | Taux d'utilisation en dessous duquel la majoration de récompense de rétention s'enclenche (indexée sur l'utilisation, jamais sur le prix — anti-Terra). |
| governor_emission_damping_max_boost | 1,5 multiplicateur | §9 | | Plafond strict du multiplicateur de la récompense des mineurs quand le gouverneur est armé (+50 % au maximum). |
| governor_dynamic_burn_tier1 | 0,1 fraction | §9 | | Fraction de brûlage des frais pour les ères 0–1 (era_max 1) quand le brûlage dynamique est armé. |
| governor_dynamic_burn_tier2 | 0,15 fraction | §9 | | Fraction de brûlage des frais pour les ères 2–3 (era_max 3) quand le brûlage dynamique est armé. |
| governor_dynamic_burn_tier3 | 0,25 fraction | §9 | | Fraction de brûlage des frais pour les ères 4+ (era_max 99, valeur sentinelle) quand le brûlage dynamique est armé. |

**Gouvernance**

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| governance_root_track_approval | 67 pour cent | §14.2 | D-015 | Seuil d'approbation constant (2/3 byzantin) de la courbe de gouvernance root / mise à niveau du protocole, encodé sous le nom APP_ROOT et utilisé par la voie de production protocol_upgrade (GOV-A, yellowpaper §14.2). |
| protocol_upgrade_support_floor | 15 pour cent | §14.2 | D-0415 | Plancher de participation (min_support) de la voie de production protocol_upgrade (Root) — un plafond de 50 % qui décroît jusqu'à un plancher de 15 % (le quorum qui manquait à SPEC-024). |

**Comité de consensus / de finalité**

<small>Morceau 123 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| babe_primary_probability_denominator | 50 dénominateur de rapport | §15.4 | | Probabilité de créneau primaire BABE c = 1/N, où la chance d'un validateur de gagner un créneau est p = 1 - (1 - c)^theta (theta = fraction de la mise en jeu). |
| aleph_max_data_branch_len | 30 blocs | §15.4 | | Nombre maximal de blocs dans une proposition de chaîne ordonnée par AlephBFT — le plafond du débit de finalité (rythme de finalité ~= cette valeur / latence d'ordonnancement ; 1,66 bloc/s mesuré avec la valeur précédente de 7, ce qui implique ~4,2 s pour ordonner une proposition). |
| aleph_max_round | 65_535 rondes | §15.4 | | Ronde AlephBFT maximale acceptée au cours d'une session. |
| aleph_gossip_protocol_version | 6 version | §15.4 | | Version du protocole de notification pour la diffusion des unités AlephBFT (/flop/aleph/N). |
| finality_committee_size | 100 unités | §15.4 | D-0539 | Taille du comité de finalisation AlephBFT : tiré uniformément, sans remise, parmi les sièges disponibles et conditionnés à la PoI de l'ensemble actif, à partir d'une graine VRF par bloc révélée avant la session (D-0539). |
| committee_seed_lookahead_blocks | 60 blocs | §15.4 | | Delta d'anticipation positif entre la dernière sortie VRF par bloc de BABE capturée et la frontière de comité Aleph (§15.4 R15.4b). |
| committee_seed_window_blocks | 10 blocs | §15.4 | | Longueur positive k de la fenêtre d'accumulation ordonnée des VRF de BABE (§15.4 R15.4b). |
| validator_attestation_threshold | 666_666_666 parties Perbill | §3.6 | D-0414 | Quorum d'attestation BFT (666_666_666 parties Perbill = 2/3), gouvernable par root ; conditionne le chemin de preuve PoI direct + les tâches fantômes. yellowpaper §3.6/§13.3. |
| attest_max_verifier_set_members | 100 unités | §15.4 | | Nombre maximal de clés de vérificateur gouvernées stockées pour un profil d'attestation. |
| attest_max_claim_signatures | 100 unités | §15.4 | | Nombre maximal de signatures acceptées par le rail de déclarations partagées de pallet_attest ; il correspond à la borne de 100 membres de l'ensemble de vérificateurs gouverné de ce rail et ne plafonne pas les lots submit_validator_attestations de pallet_flop_poui, qui sont bornés par le poids de l'appel et la longueur du bloc. |
| poui_tee_v1_profile_id | H256([4u8; 32]) identifiant de profil | §15.4 | | Identifiant du profil gouverné d'attestation partagée pour les déclarations PoI TEE v1. |
| poui_tee_v1_profile_version | 1 version de profil | §15.4 | | Version initiale du profil pour les déclarations PoI TEE v1. |

**Politique de sécurité des validateurs**

<small>Morceau 124 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| validator_rotation_interval_blocks | 2_592_000 blocs | §15.5 | D-0416 | [REMPLACÉ — D-0539] Conservé dans le runtime jusqu'à ce que la resélection par session remplace do_rotate. |
| validators_to_eject | 50 unités | §15.5 | D-0539 | [REMPLACÉ — D-0539] Conservé dans le runtime jusqu'à ce que la resélection par session remplace do_rotate. |
| validators_to_promote | 50 unités | §15.5 | D-0539 | [REMPLACÉ — D-0539] Conservé dans le runtime jusqu'à ce que la resélection par session remplace do_rotate. |
| validator_active_set_cap | 1_000 unités | §9.3 | D-0437 | Nombre maximal de validateurs actifs dans ActiveValidators (admis par la resélection par session (R15.5) ou par le rétablissement un_jail/rejoin). yellowpaper §9.3 R9.9, §15.5. |
| validator_min_active_validators | 4 unités | §15.5 | | Ensemble actif minimal préservé par la rotation et par tout chemin de retrait. |
| validator_rotation_churn_percent | 10 pour cent | §15.5 | D-0539 | [REMPLACÉ — D-0539] Conservé dans le runtime jusqu'à ce que la resélection par session remplace do_rotate. |
| validator_min_scored_samples | 3 unités | §15.5 | D-0539 | [REMPLACÉ — D-0539] Conservé dans le runtime jusqu'à ce que la resélection par session remplace do_rotate. |
| ejection_cooldown_blocks | 604_800 blocs | §15.5 | D-0539 | [REMPLACÉ — D-0539] Conservé dans le runtime jusqu'à ce que la resélection par session remplace do_rotate. |
| validator_unbonding_blocks | 1_814_400 blocs | §13 | D-0419 | Verrouillage de la sortie de mise en jeu des validateurs (~21 j) ; borne le retrait après une faute. yellowpaper §13. |
| validator_extended_downtime_slash_percent | 5 pour cent | §13.2 | D-0409 | Fraction confisquée pour indisponibilité prolongée d'un validateur (suivie du retrait). yellowpaper §13.2. |
| validator_growth_numerator | 109 rapport | §15.2 | D-0413 | [OBSOLÈTE — D-0539] Numérateur de l'ancien facteur de capitalisation annuelle du plancher de mise en jeu minimale des validateurs (109/100 = +9 %/an) ; le plancher est constant sous D-0539, et la constante du runtime est conservée en attendant son retrait du runtime. yellowpaper §15.2. |
| validator_growth_denominator | 100 rapport | §15.2 | D-0413 | [OBSOLÈTE — D-0539] Dénominateur associé à validator_growth_numerator (109/100 = +9 %/an) ; conservé en attendant son retrait du runtime. yellowpaper §15.2. |

<small>Morceau 125 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| validator_reward_bond_ppt | 500 pour mille | §9.1 | D-0539 | Part de la jambe des validateurs de la récompense de bloc de chaque siège actif qui est engagée et verrouillée : à 500 ppt, 50 % de la part sont ajoutés à la mise en jeu propre engagée du siège et à son verrou, et 50 % sont liquides à l'émission ; toutes les jambes de frais des validateurs sont liquides (D-0539 ; yellowpaper §9.1 R9.13). |
| validator_unlock_duration_blocks | 315_360_000 blocs | §8.2 | D-0539 | Durée du déblocage linéaire d'une attribution Validator (à partir du bloc 0 pour l'attribution de genèse) et de chaque tranche de récompense engagée (à partir de son engagement) : cinq intervalles de division par deux, 5 x halving_interval_blocks (D-0539). |

**Garde-fou de comptage**

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| throughput_tripwire_gflops_per_sec | 2_000_000 G_n/s | §4.2 | D-0405 | Rejeter (ne jamais écrêter) toute déclaration dont le gn*1000/latency_ms implicite dépasse cette valeur ; ne fait que rejeter, gouvernable, actif par défaut. yellowpaper §4.2. |
| soft_tier_spot_check_rate_ppm | 25_000 ppm | §7.1 | | Exposition aux contrôles inopinés des canaux du niveau SOFT, publiée avec l'événement d'instantané de calibration pour la tarification de l'audit de qualité. yellowpaper §7.1. |

**Règlement des canaux de calcul**

<small>Morceau 126 — traduit à la main, sans achat.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| refund_penalty_phi_percent | 20 pour cent | §12.1 | D-0422 | Fraction de pénalité statique phi de D-0422 sur le séquestre inutilisé, en cas de clôture anticipée ambiguë ; la pénalité va à 100 % à FLOPFoundationAccount, sans brûlage (R9.10), jamais au mineur. |
| channel_max_settlement_turns | 1_024 unités | §12.1 | | Plafond strict du nombre de VerifiedTurns par lot settle/force_settle, et plafond du max_turns d'un SLA à l'ouverture. |
| channel_max_session_activation_bytes | 65_536 octets | §12.1 | | Plafond d'allocation DA par activation pour une session Open financée. |
| channel_max_merkle_path_len | 64 unités | §12.1 | | Longueur maximale du chemin d'authentification de Merkle par VerifiedTurn (prouve l'appartenance à un arbre d'au plus 2^64 feuilles). |
| channel_base_per_turn | 1 unité de base (10^-18 FLOP) | §12.1 | D-0554 | Frais fixes par tour du tarif en deux parties (#719, option A) : turn_pay = BasePerTurn + price_per_gn · G_n, où le price_per_gn d'un canal au comptant est le prix du registre des modèles épinglé à l'ouverture (D-0554) ; les canaux à terme et les canaux au comptant ouverts avant D-0554 gardent un atome par G_n. |
| channel_c_turn_fixed | 1 unité de base (10^-18 FLOP) | §12.1 | | Plancher de coût fixe par tour que BasePerTurn doit couvrir (#719). integrity_test vérifie que BasePerTurn ≥ CTurnFixed, pour que les tours de poussière ne soient pas déficitaires pour le mineur et le réseau. |
| channel_dispute_window_blocks | 604_800 blocs | §12.1 | D-0403 | Fenêtre de litige / de contestation de session (7 j) ; integrity_test impose <= DaEphemeralRetention (14 j). yellowpaper §12.1. |
| channel_dispute_response_window_blocks | 7_200 blocs | §12.1 | D-0403 | Délai pour répondre à un litige ouvert (2 h) ; l'absence de réponse vaut verdict de fraude par défaut. yellowpaper §12.1. |
| channel_toploc_escalation_window_blocks | 7_200 blocs | §12.1 | D-0431 | #754 : fenêtre (2 h) dont disposent les validateurs pour résoudre une escalade TOPLOC en bande intermédiaire (rapport plus fort → confiscation, ou levée par le quorum) avant qu'elle n'expire sans conclusion (remboursement intégral de l'agent, pas de paiement au mineur, pas de confiscation). |
| channel_challenger_bond | 100 FLOP | §12.1 |  | Caution que dépose un contestataire pour ouvrir un litige de session (contre le harcèlement). yellowpaper §12.1. |
| slash_fraud_percent | 100 pour cent | §13.2 | D-0529 | Classe de faute à confiscation intégrale (100 % versés à FLOPFoundationAccount, sans brûlage selon D-0529) : Collusion / EvidenceForgery / échec d'attestation TEE / équivoque corrélée / double dépense → confiscation de 100 % + exclusion + liste noire. yellowpaper §13.2. |
| channel_audit_forfeit_slash_ppm | 1_000_000 ppm | §12.1 | D-0403 | #844, publier ou perdre : plancher de la confiscation pour défaut de disponibilité des données d'audit, en ppm de la valeur de la fenêtre de règlement retenue. |
| inference_fee_miner_share_ppt | 850 pour mille | §12.1 | D-0525 | #2702 (D-0525) : décision de la direction (Shu, 2026-10-14). |
| inference_fee_validator_share_ppt | 150 pour mille | §9 | D-0525 | #2702 (D-0525) : décision de la direction (Shu, 2026-10-14). |
| inference_fee_initialization_batch | 1 validateur par bloc | §12.1 | D-0545 | Nombre maximal de sièges de validateur initialisés par bloc avant l'activation prospective du crédit de frais. |
| audit_fee_split_ppm | 10_000 ppm | §9 | D-0403 | #846, #2702 (D-0525) : 1 % ratifié (10_000 ppm) du paiement de règlement, prélevé sur la jambe de frais des validateurs de 15 % vers le pool d'audit, qui paie les validateurs pour le travail d'audit. |
| audit_fee_per_turn | 1 FLOP | §12.1 | D-0403 | #846 : frais fixes qu'un validateur assigné par VRF réclame par verdict d'audit au pool d'audit (claim_audit_fee), sous condition de preuves soumises et de solvabilité du pool (pas de chemin de devoir non payé). 1 FLOP, valeur provisoire ; la gouvernance peut la recalibrer sur le coût d'audit mesuré. |
| channel_ack_window_blocks | 600 blocs | §12.1 |  | Fenêtre laissée à un mineur désigné pour répondre par force_ack à un force_open sans permission, avant que expire ne rembourse le séquestre. yellowpaper §12.1, annexe C.3. |
| min_force_open_escrow_for_failed_ack | 0,05 FLOP | §12.1 | D-0423 | Séquestre minimal d'un force_open pour qu'une demande expirée et non acquittée incrémente le compteur FailedAcks du mineur désigné. |

**Bande TOPLOC dérivée (fixée par la gouvernance par modèle et par précision ; #685, #705)**

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| toploc_band_constants_fields | kappa_profile_hash structurel | | | Constantes engagées de la bande TOPLOC dérivée, par couple (modèle, précision), consommées par band_verdict / report_toploc_mismatch : kappa_profile_hash, band_tau_accept, band_tau_slash, challenge_k, challenge_window_w. |
| toploc_band_tau_accept_bf16_milli | 2_900 milli_exponent_error | | | Seuil d'acceptation bf16 dérivé τ_accept≈2,9 erreurs d'exposant, en millièmes (×1000). |
| toploc_band_tau_slash_bf16_milli | 185_600 milli_exponent_error | | | Seuil de confiscation bf16 dérivé τ_slash≈185,6 erreurs d'exposant, en millièmes (×1000). |
| toploc_band_eng29_threshold_milli | 38_000 milli_exponent_error | | | Seuil d'erreur d'exposant d'ENG-29, déployé empiriquement (38), en millièmes. |
| toploc_band_kappa_within_llama31_8b_bf16 | 4,5 sans dimension | | | κ intra-couche ajusté / retenu pour Llama-3.1-8B bf16 (ENG-29). |

**Registre des modèles (ensembles de politiques de décodage)**

<small>Morceau 127 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| max_decode_policies_per_model | 32 unités | | | Nombre maximal d'empreintes de politique de décodage épinglables dans l'ensemble autorisé facultatif d'un modèle (BoundedDecodePolicySet = BoundedVec). |

**Bande de tokens par octet du certificat de comptage (#871)**

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| tokens_per_byte_band_ppm_llama3 | 500_000 ppm | §4 | | Borne supérieure certifiée du nombre honnête de tokens par octet pour le tokeniseur de Llama-3 (ppm ; 500000 = 0,5 token/octet) — le champ du registre des modèles, par couple (modèle, tokeniseur), qui plafonne la contrainte de bourrage (e) du certificat de comptage : prompt_tokens ≤ ⌈len(input_bytes) · band/1e6⌉ et generated_tokens ≤ ⌈(len(output_bytes) + 1) · band/1e6⌉ (#871, spécification whitepaper/research/metering-cert-spec.md §4). |

**Version du circuit du certificat de comptage + registre des identifiants d'image invitée (#929)**

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| metering_cert_circuit_version | 3 version | | | Agencement de circuit, épinglé par la gouvernance, par rapport auquel le certificat de comptage fait sa preuve (feuille de transcription V3, #929). |
| metering_cert_guest_image_id | OptionQuery valeur par défaut du stockage | | | Identifiant d'image invitée RISC0, épinglé par la gouvernance, pour le certificat de comptage (zone de sûreté, #945). |

**Frais de transaction (valeurs en vigueur)**

<small>Morceau 128 — traduit à la main, sans achat.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| tx_fee_burn_percent_live | 0 pour cent | §9.1 | D-0529 | Fraction brûlée, EN VIGUEUR, des frais de transaction base + longueur + poids (0 % ; D-0529). |
| tx_fee_author_share_percent_live | 100 pour cent | §9 | D-0529 | Part, EN VIGUEUR, des frais de transaction versée à l'auteur du bloc (= 100 % de l'ensemble des frais avec un brûlage de 0 %, D-0529). |
| tx_weight_to_fee | 5_000_000 unités de base/poids (1 unité de base = 10^-18 FLOP) | §9.1 | | ConstantMultiplier de WeightToFee ; composante par unité de poids des frais de base (plancher effectif : MinimumMultiplier = 1,0). yellowpaper §9.1. |
| tx_length_to_fee | 5_000_000 unités de base/octet (1 unité de base = 10^-18 FLOP) | §9.1 | | ConstantMultiplier de LengthToFee ; composante par octet des frais de base. yellowpaper §9.1. |
| tx_target_block_fullness_percent | 75 pour cent | §9.1 | | Cible de congestion du multiplicateur TargetedFeeAdjustment (il relève les frais au-dessus du plancher de base à mesure que les blocs se remplissent). yellowpaper §9.1. |
| tx_operational_fee_multiplier | 5 rapport | §9.1 | | Multiple de majoration appliqué aux appels de classe opérationnelle. Configuration de pallet_transaction_payment. |

**Disponibilité des données**

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| da_ephemeral_retention_blocks | 1_209_600 blocs | §5.3 | D-0412 | Rétention W (14 j) des blobs DA Ephemeral (rapports d'attestation, preuves, transcriptions, entrées-sorties) ; borne la fenêtre de contestation de session. yellowpaper §5.3. |
| da_shard_count | 6 unités | §5.3 | D-0402 | Nombre de fragments du codage par effacement de la DA R = 6, Reed-Solomon de rendement 1/2 (k = 3+3, 3 quelconques reconstruisent). yellowpaper §5.3. |
| da_min_replication_factor | 3 unités | §5.3 | D-0402 | Seuil de reconstruction Reed-Solomon de la DA k = 3 (k fragments quelconques sur R reconstruisent) ; plancher strict du da_shard_count gouvernable, pour que R < k (non reconstructible) soit inatteignable. yellowpaper §5.3. |
| da_lease_deposit_per_byte | 200 FLOP par 10^9 octets (= 2e-7 FLOP/octet) | §5.3 | D-0412 | Dépôt anti-abus remboursable de D-0412 pour la DA sous bail (poids de modèles) : dépôt = octets × DepositPerByte, retenu chez l'éditeur (jamais un revenu de validateur), rendu en entier à l'élagage ou au retrait. |

**Jeu d'essai des bons**

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| voucher_fixture_record_limit | 1_024 enregistrements | | | Borne existante du nombre d'enregistrements pour les gains authentifiés du jeu d'essai, et pour les enregistrements d'événements ou de jambes crédités et de retenues de séquestre, tant du jeu d'essai que du profil dormant. |

**Portefeuille d'agent / clés de session**

<small>Morceau 129 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| agent_cap_window_blocks | 86_400 blocs | §6.2 | | Fenêtre du plafond de dépense journalier du portefeuille et de la session : elle se réinitialise à la première dépense faite 86 400 blocs ou plus après la création du portefeuille ou de la session, ou après la réinitialisation précédente. |
| agent_identity_min_stake | 10 FLOP | §12.3 | | Mise en jeu minimale réservée pour enregistrer une identité d'agent ; elle n'est ni brûlée ni confisquée. |
| circuit_breaker_window | 60 blocs | §6.2 | | Fenêtre fixe du disjoncteur des clés de session d'agent (60 blocs) : la branche du nombre de transactions et celle de la dépense déclenchent chacune indépendamment, restent enclenchées jusqu'à la fin de la fenêtre, puis se réinitialisent d'elles-mêmes. yellowpaper §6.2. |
| circuit_breaker_tx_count | 100 unités | §6.2 | | Branche du nombre de transactions du disjoncteur des clés de session d'agent : déclenche à 100 transactions dans la fenêtre, indépendamment de circuit_breaker_flop_cap. yellowpaper §6.2. |
| circuit_breaker_flop_cap | 250 FLOP | §6.2 | | Dépense maximale par fenêtre du disjoncteur des clés de session d'agent (triplet 60 blocs / 100 tx / 250 FLOP). yellowpaper §6.2. |

**Pour référence seulement** — valeurs canoniques documentées, à emplacement unique ou pas encore branchées sur le contrôle entre langages (`enforce: false`).

<small>Morceau 130 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| validator_min_self_stake_ratio_percent | 20 pour cent | §15.2 | | Ancien taux minimal de mise en jeu propre d'un validateur lorsque le soutien parrainé est activé (§15.2). |
| validator_work_recency_window_blocks | 86_400 blocs | §15.2 | | Fenêtre de récence de la tâche de vérification acceptée, pour l'éligibilité au comité PoI (§15.2, R15.4c). |
| protocol_upgrade_approval | 67 pour cent | §14.2 | GOV-A | Approbation de la voie de production protocol_upgrade (Root) (2/3 BFT constant) ; en vigueur sous le nom APP_ROOT (appliquée plus haut par governance_root_track_approval + protocol_upgrade_support_floor). |
| protocol_upgrade_decision_period | 28 jours | §14.2 | | [RATIFY] fenêtre de délibération de la voie protocol_upgrade. yellowpaper §14.2. |
| protocol_upgrade_enactment_timelock | 1_209_600 blocs | §14.1 | | 14 j à 1 s — min_enactment_period du Scheduler (verrou temporel des mises à niveau). yellowpaper §14.1. |
| fip_decision_deposit | RATIFY FLOP | §14.2 | | [RATIFY] dépôt de décision, barrière anti-abus pour les référendums protocol_upgrade (libellé en FLOP ; montant à déterminer). yellowpaper §14.2. |
| emergency_override_timelock | 259_200 blocs | | SPEC-015 | 72 h à 1 s — verrou temporel du dispositif d'urgence de pallet_emergency_override (réservé à root). |
| emergency_override_cooldown | 604_800 blocs | | SPEC-015 | 7 j à 1 s — écart minimal entre deux dérogations d'urgence. |
| governance_vote_locking_period | 604_800 blocs | | | VoteLockingPeriod de conviction de 7 j (pallet_conviction_voting, en vigueur).. |
| sudo_pallet_index | 50 index | §14.1 | GOV-B | pallet_sudo — Root d'amorçage pendant le devnet et le testnet ; RETIRÉ / neutralisé à la passation de la genèse du mainnet (GOV-B). yellowpaper §14.1. |
| subsidy_total_per_block | 16 FLOP | §9 | D-0436 | 8 Labs + 8 Foundation à l'ère de division par deux 0 (années 1-2), en plus de la récompense de 96 FLOP (yellowpaper §9) ; divisée par deux avec la récompense (era(b) = ⌊b / H⌋ : 16 -> 8 -> 4 -> 2 -> 1 au total) et exactement 0 à partir de l'ère 5 (b = 315 360 000), où la récompense atteint son plancher. |
| emission_at_end_of_era6 | 12_109_823_904 FLOP | | D-0436 | 2·R₀·H − R₀ = 12 109 823 904 (2·R₀·H = 12 109 824 000 avant de retrancher le bloc de genèse 0 non récompensé, R9.7), atteint à la fin de l'ère 6 (bloc 441 503 999, ~année 14) avec max_halvings=5 — une ère plus tôt que ne le plaçait l'ancien maxHalvings=6, remplacé (d'où le changement de nom depuis emission_at_end_of_era7). |

<small>Morceau 131 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| emission_through_halving_eras | 11_920_607_904 FLOP | | D-0436 | R₀·H·63/32 − R₀ = 63 072 000 × (96+48+24+12+6+3) − 96 = 11 920 607 904 (11 920 608 000 avant de retrancher le bloc de genèse 0 non récompensé, R9.7) = émission cumulée sur la phase de division par deux (fin de l'ère 5, bloc 378 431 999, ~année 12) avec max_halvings=5. |
| floor_annual_emission | 94_608_000 FLOP | | D-0436 | queue du plancher perpétuel : 3 FLOP/bloc × 31 536 000 blocs/an (= 189 216 000 FLOP/ère). |
| max_delegators_per_miner | 10_000 unités | §6.1 | D-0530 | [OBSOLÈTE — D-0530] Remplacé par la décision de n'admettre que la mise en jeu propre des opérateurs (§6.1, §15.2) ; l'ancienne constante MinerStaking.MaxDelegatorsPerMiner est conservée en attendant le nettoyage du pallet. |
| agent_daily_cap_autonomous | 500 FLOP | §6.2 | | Plafond journalier du scénario d'agent autonome dans le simulateur ; le runtime stocke le daily_cap choisi par chaque portefeuille à create_wallet, au lieu d'imposer une constante globale de 500 FLOP ; yellowpaper §6.2. |
| agent_per_tx_limit | 100 FLOP | | | |
| attestation_outage_pause_cap_blocks | 14_400 blocs | §13.0 | | Plafond de 4 h, conçu mais non construit, sur les suspensions par canal des horloges qui dépendent de l'attestation, selon R13.0e / O1 ; aucun emplacement d'implémentation dans le runtime ni dans un pallet. yellowpaper §13.0. |
| da_endpoint_deposit | VFY (= 1 FLOP) | | | Dépôt anti-abus remboursable, retenu tant que l'annonce du point d'accès de service DA d'un validateur existe dans DaRegistry ; 1 VFY = 1 FLOP. Retenu sous HoldReason ; libéré en entier par clear_endpoint. |
| da_max_endpoint_bytes | 256 octets | | | Longueur maximale, en octets UTF-8, de l'URL du point d'accès de service DA d'un validateur stockée dans DaRegistry (p. ex. 'http://host:7000'). |
| validator_stake_value_coupled_floor | dynamique FLOP | | D-0413 | D-0413 (C5) : plancher de mise en jeu couplé à la valeur k·V_booked, réajusté par la gouvernance (stockage ValueCoupledStakeFloor, valeur par défaut 0 = identique à la base). |
| security_kappa_extractable | 0,2 sans dimension | | DEC-5 | HYPOTHÈSE — PAS un théorème ; une entrée de risque de la gouvernance / de DEC-5. κ = fraction de la valeur réalisée V_booked qu'extrait une rupture réussie de la sûreté d'AlephBFT ; le levier sur lequel repose le plancher de mise en jeu couplé à la valeur (k ≥ m·κ/(θ·N·σ·δ), linéaire en κ — k_threshold_scales_with_kappa). |
| da_deposit_max_step_factor | 100 rapport | | | MAX_DEPOSIT_STEP_FACTOR de pallet_da_registry : un seul appel set_deposit_per_byte peut déplacer le dépôt d'un facteur ≤100× dans un sens ou dans l'autre (anti-choc ; le plancher strict est >0). |

<small>Morceau 132 — traduit à la main, sans achat.</small>

| Paramètre | Valeur | § | Décision | Description |
| --- | --- | --- | --- | --- |
| governance_param_max_step_pct | 50 pour cent | | | MAX_STEP_PCT : la borne proportionnelle par entrée en vigueur du MODÈLE FORMEL (100·|Δ| ≤ pct·|old|), dont l'invariance est prouvée dans le rail côté modèle ; le runtime instancie la même FORME proportionnelle paramètre par paramètre (p. ex. da_deposit_max_step_factor), avec sa propre amplitude. |
| da_serve_or_slash_percent | 1 pour cent | §5.3 | D-0402 | Borne Liveness de « servir ou être confisqué » : un validateur qui échoue à un audit DA est confisqué de ≤1 % (borné, pas une fraude). yellowpaper §5.3. |
| slash_liveness_percent | 1 pour cent | §13.2 | D-0409 | Confiscation pour faute de disponibilité (mise à l'écart > 300 blocs). yellowpaper §13.2. |
| slash_equivocation_lone_percent | 50 pour cent | §13.2 | D-0420 | Confiscation pour équivoque isolée (courbe corrélée de type Eth2 ; +50 % rendus après 180 j, ≥1/3 corrélés → 100 %). yellowpaper §13.2. |
| session_key_expiry_days | 10 jours | §6.2 | | Conversion, à la cadence cible, de la limite de 864 000 blocs des clés de session (yellowpaper §6.2) : environ 10 j avec des blocs de 1 s sans interruption, non une borne supérieure en temps d'horloge ; vérifiée par rapport au runtime et à blocks_per_day. |
| blackout_revoke_blocks | 86_400 blocs | §8 | | Interruption en acquisition conditionnée à la performance : une capacité < 10 % pendant 86 400 blocs continus (~1 j) révoque l'attribution (confiscation de 1,0×). yellowpaper §8. |
| performance_score_weights | 40/30/20/10 pour cent | §15.4 |  | Score de performance composite d'un validateur : 40 % de temps de disponibilité + 30 % de block_rate + 20 % d'exactitude + 10 % de latence (en parties pour 10 000) ; l'entrée du plancher de rotation. yellowpaper §15.4/§15.5. |

**Noms d'un langage à l'autre (canonique ⇄ Rust ⇄ Lean ⇄ Quint).** Une même valeur du protocole porte, par convention, un identifiant différent selon le langage ; les valeurs concordent là où un langage fixe le chiffre réel (hors démonstration). Les lignes appliquées sont contrôlées en valeur par rapport à l'emplacement Rust par `check_params.py`.

<small>Morceau 133 — le mineur payé pour le premier jet a rendu ce passage en anglais ; il a été traduit à la main.</small>

| Paramètre | Rust (runtime) | Lean (lean-proofs) | Quint (formal-specs) |
| --- | --- | --- | --- |
| genesis_supply | FLOP_TOTAL_SUPPLY | HalvingBoundary.genesisSupply | GENESIS_MICRO |
| validator_min_stake | ValidatorInitialMinimumStake | — | — |
| initial_block_reward | RewardInitialPerBlock | Emission.initialReward | P_EMISSION_CAP |
| max_halvings | RewardMaxHalvings | Emission.maxHalvings | MAX_HALVINGS |
| floor_reward | — | Emission.floorReward | FLOOR_MICRO |
| miner_share_ppt | MINER_SHARE_PPT | SettlementInt.BlockRewards.minerPpt | — |
| validator_share_ppt | VALIDATOR_SHARE_PPT | SettlementInt.BlockRewards.validatorPpt | — |
| agent_share_ppt | AGENT_SHARE_PPT | SettlementInt.BlockRewards.agentPpt | — |
| staker_share_ppt | STAKER_SHARE_PPT | SettlementInt.BlockRewards.stakerPpt | — |
| reward_distribution_period_blocks | RewardDistributionPeriodBlocks | — | PERIOD_BLOCKS |
| reward_payout_block_share_percent | RewardPayoutBlockSharePercent | — | — |
| gn_decay_factor_ppb | DEFAULT_GN_DECAY_FACTOR_PPB | — | DEFAULT_DECAY_PPB |
| finality_committee_premium_weight_ppm | FINALITY_COMMITTEE_PREMIUM_WEIGHT_PPM | — | — |
| poui_submission_window_blocks | PouiEpochDurationBlocks | — | — |
| poui_max_submissions_epoch | PouiMaxSubmissionsPerEpoch | — | — |
| governance_root_track_approval | APP_ROOT | — | P_APPROVAL_FLOOR |
| babe_primary_probability_denominator | PRIMARY_PROBABILITY | — | — |
| aleph_max_data_branch_len | MAX_DATA_BRANCH_LEN | — | — |
| aleph_max_round | MAX_ROUND | — | — |
| finality_committee_size | AlephMaxCommittee | — | — |
| committee_seed_lookahead_blocks | CommitteeSeedLookaheadBlocks | — | — |
| committee_seed_window_blocks | CommitteeSeedWindowBlocks | — | — |
| validator_attestation_threshold | PouiDefaultValidatorAttestationThreshold | — | — |
| attest_max_verifier_set_members | AttestMaxVerifierSetMembers | — | — |
| attest_max_claim_signatures | AttestMaxClaimSignatures | — | — |
| poui_tee_v1_profile_id | POUI_TEE_V1_PROFILE_ID | — | — |
| poui_tee_v1_profile_version | PouiTeeV1Profile | — | — |
| validator_rotation_interval_blocks | RotationIntervalBlocks | — | — |
| validators_to_eject | ValidatorsToEject | — | — |
| validators_to_promote | ValidatorsToPromote | — | — |
| validator_active_set_cap | ValidatorActiveSetCap | — | — |
| validator_min_active_validators | ValidatorMinActiveValidators | — | — |
| validator_rotation_churn_percent | ValidatorRotationChurnPercent | — | — |
| validator_min_scored_samples | ValidatorMinScoredSamples | — | — |
| ejection_cooldown_blocks | EjectionCooldownBlocks | — | — |
| validator_unbonding_blocks | ValidatorUnbondingPeriodBlocks | — | — |
| validator_extended_downtime_slash_percent | ValidatorExtendedDowntimeSlash | — | — |
| validator_growth_numerator | ValidatorGrowthNumerator | — | — |
| validator_growth_denominator | ValidatorGrowthDenominator | — | — |

<small>Morceau 134 — le mineur payé pour le premier jet a rendu ce passage en anglais ; il a été traduit à la main.</small>

| Paramètre | Rust (runtime) | Lean (lean-proofs) | Quint (formal-specs) |
| --- | --- | --- | --- |
| validator_reward_bond_ppt | ValidatorRewardBondPpt | — | — |
| validator_unlock_duration_blocks | ValidatorUnlockDurationBlocks | — | — |
| throughput_tripwire_gflops_per_sec | PouiGnThroughputCeilingGflopsPerSec | — | — |
| refund_penalty_phi_percent | ChannelRefundPenalty | — | — |
| channel_max_settlement_turns | ChannelMaxSettlementTurns | — | — |
| channel_max_session_activation_bytes | ChannelMaxSessionActivationBytes | — | — |
| channel_max_merkle_path_len | ChannelMaxMerklePathLen | — | — |
| channel_base_per_turn | ChannelBasePerTurn | — | — |
| channel_c_turn_fixed | ChannelCTurnFixed | — | — |
| channel_dispute_window_blocks | ChannelDisputeWindow | — | — |
| channel_dispute_response_window_blocks | ChannelDisputeResponseWindow | — | — |
| channel_toploc_escalation_window_blocks | ChannelToplocEscalationWindow | — | — |
| channel_challenger_bond | ChannelChallengerBond | — | — |
| channel_audit_forfeit_slash_ppm | ChannelAuditForfeitSlashPpm | — | — |
| inference_fee_miner_share_ppt | InferenceFeeMinerSharePpt | — | — |
| inference_fee_validator_share_ppt | InferenceFeeValidatorSharePpt | — | — |
| inference_fee_initialization_batch | InferenceFeeInitializationBatch | — | — |
| audit_fee_split_ppm | ChannelAuditFeeSplitPpm | — | — |
| audit_fee_per_turn | ChannelAuditFeePerTurn | — | — |
| channel_ack_window_blocks | ChannelAckWindow | — | — |
| min_force_open_escrow_for_failed_ack | MinForceOpenEscrowForFailedAck | — | — |
| toploc_band_tau_accept_bf16_milli | — | ToplocBandInt.tauAcceptBf16 | — |
| toploc_band_tau_slash_bf16_milli | — | ToplocBandInt.tauSlashBf16 | — |
| toploc_band_eng29_threshold_milli | — | ToplocBandInt.eng29Threshold | — |
| max_decode_policies_per_model | MAX_DECODE_POLICIES_PER_MODEL | — | — |
| tokens_per_byte_band_ppm_llama3 | — | MeteringCertInt.tokensPerByteBandPpmLlama3 | — |
| tx_fee_burn_percent_live | BurnFees | — | — |
| tx_fee_author_share_percent_live | AllFeesToAuthor | — | — |
| tx_weight_to_fee | TransactionPicosecondFee | — | — |
| tx_length_to_fee | TransactionByteFee | — | — |
| tx_target_block_fullness_percent | TargetBlockFullness | — | — |
| tx_operational_fee_multiplier | OperationalFeeMultiplier | — | — |
| da_ephemeral_retention_blocks | DaEphemeralRetention | — | — |
| da_shard_count | DaReplicationFactor | — | — |
| da_min_replication_factor | MIN_REPLICATION_FACTOR | k | — |
| da_lease_deposit_per_byte | DaDepositPerByte | — | — |
| voucher_fixture_record_limit | voucher_devnet::RECORD_LIMIT | — | — |
| agent_cap_window_blocks | AgentEpochLength | — | — |
| agent_identity_min_stake | AgentIdentityMinStake | — | — |

<small>Morceau 135 — le mineur payé pour le premier jet a rendu ce passage en anglais ; il a été traduit à la main.</small>

| Paramètre | Rust (runtime) | Lean (lean-proofs) | Quint (formal-specs) |
| --- | --- | --- | --- |
| circuit_breaker_window | SessionKeysCircuitBreakerPeriod | — | — |
| circuit_breaker_tx_count | SessionKeysCircuitBreakerMaxTxs | — | — |
| circuit_breaker_flop_cap | SessionKeysCircuitBreakerMaxSpend | — | — |
| validator_min_self_stake_ratio_percent | ValidatorMinSelfStakeRatio | — | — |
| validator_work_recency_window_blocks | ValidatorWorkRecencyWindow | — | — |

**Grandeurs dérivées et constantes narratives** — valeurs structurelles, formules et constantes de mécanisme qui ne font
*pas* partie du contrat numérique vérifié par la machine ci-dessus (elles figurent donc ici, non dans le fichier des paramètres) :

<small>Morceau 136 — traduit à la main, sans achat.</small>

| Paramètre | Valeur | § | D-id |
| --- | --- | --- | --- |
| Intervalle de bloc / enveloppe de longueur du runtime | 1 s / 5 Mio au maximum, 75 % en classe Normal ; pas de profil de capacité mesuré | 2.1 / 5.2 | D-0401, D-0502 |
| Finalité / tolérance BFT | déterministe une fois l'ordre établi ; pas de cible de latence / strictement < ⅓ de sièges byzantins au comité | 2.1 | D-0401, D-0501, D-0502 |
| Sélection du comité | conditionnée à la PoI : mise en jeu + tâche de vérification récemment acceptée (hp-consensus::select_committee ; R15.4c) | 2.1 / 2.3 / 15.4 | D-0401, D-0439 |
| Moteur de consensus | production de blocs BABE + finalité AlephBFT, un BFT-DAG avec mise en jeu ; pallet_aleph, index 104 du runtime, communique LastFinalized à AlephFinalizedPrefix | 2 | D-0401 |
| Coût Sybil / identité de mineur et de contrôleur | ≥10k FLOP de base + dépôt de capacité + inventaire attesté + plafond renouvelable actif | 2.4 | D-0418, D-0433 |
| Confiscation des validateurs | Liveness 1 % (mise à l'écart > 300 blocs) / indisponibilité prolongée 5 % (exclusion > 24 h) ; Equivocation corrélée — isolée 50 % (+50 % rendus après 180 j) → ≥⅓ corrélés 100 % ; Collusion / EvidenceForgery / TEE / DoubleSpend 100 % + exclusion + liste noire | 11 / 13.2 | D-0409, D-0420 |
| Verrou de confiscation à la sortie de mise en jeu | pas d'achèvement de la sortie tant qu'une session, un litige ou un audit est ouvert ; délai de déblocage ≥ fenêtre de litige + résolution (mineur [LIVE] ; gel côté validateur et composition des marges : E.57) | 6.1 / 13 | D-0419 |
| Rotation des validateurs | RotationIntervalBlocks ; ordonnée par mise en jeu, conditionnée à un plancher de performance minimale fondé sur le travail vérifié et la vivacité ; exclusion / promotion = 50, délai de ~7 j | 6.1 / 13.2 | D-0416, D-0409 |
| G_n / F_eff | F_eff/10⁹ ; comptabilité déterministe du travail de référence (hp_poui::flop_meter), distincte de la mesure physique des instructions | 4.1 / 4.2 | D-0405, D-0501 |
| Plafond du garde-fou de débit | rejet si gn·1000/latency_ms > 2 000 000 GFLOPS/s (ne fait que rejeter, n'écrête jamais gn ; gouvernable, actif par défaut) | 4.2 | D-0405 |
| Heuristique (contrôle de vraisemblance uniquement) | 2·P_active·N + 2·n_layer·n_ctx·d_attn, ~2–3× | 4.2 | D-0405 |
| model_hash | racine mesurée (empaqueteur reproductible [tools/modelpack]) : racine de contenu content-v1 de la table SHA-256 par fichier pour les nouveaux enregistrements, racine dm-verity verity-v1 pour les précédents ; hachée de nouveau par chaque chargeur, étendue à RTMR3, épinglée dans le registre par couple (modèle, précision), Vk::V3 à échec fermé (*fail-closed*) | 3.3 | D-0404, D-0535 |
| Quorum d'attestation des validateurs | fraction BFT, 2/3 par défaut (ValidatorAttestationThreshold : Perbill, gouvernable par root) ; ceil(active_count × threshold).max(1) signatures distinctes de validateurs actifs exigées | 3.6, 13.3 | D-0414 (remplace D-0406) |
| Extrinsèque d'attestation du rail direct | 18 434 o pour active=100/q=67 ; 36 859 o au maximum pris en charge, active=200/q=134 ; aucune déduction sur le débit | 5.3 | D-0502 |
| DA du protocole (validateurs, souveraine, §5.3) | R = 6 fragments, Reed–Solomon de rendement ½ (k=3+3, 3 quelconques reconstruisent) ; rétention Ephemeral W = 14 j ; échéance d'audit ~5 min ; « servir ou être confisqué » borné à 1 % (Liveness) ; pas de frais de DA par octet — la DA est un devoir de validateur, financé par la part de récompense des validateurs (D-0412) | 5.3 | D-0402, D-0412 |

<small>Morceau 137 — traduit à la main, sans achat.</small>

| Paramètre | Valeur | § | D-id |
| --- | --- | --- | --- |
| Stockage DA sous bail des modèles (D-0407) | durée de bail par défaut 180 j ; unité de durée / granularité des prolongations 30 j ; avertissement d'expiration 30 j avant lease_end (une seule fois, paresseux) ; grâce de 14 j (= W) ; pas de frais de stockage — top_up_lease est gratuit (transaction seule) ; un dépôt anti-abus remboursable = octets × DepositPerByte est retenu (motif de retenue dédié) et rendu en entier à l'élagage ou au retrait volontaire (D-0412) ; une épingle d'usage bloque l'élagage ; l'élagage est récupérable (racine déterministe), la réactivation verrouille de nouveau le dépôt | 5.3 | D-0407, D-0412 |
| Expiration / plafonds des clés de session | ≤10 j (SessionKeysMaxDuration = 864 000 blocs de 1 s) ; plafonds par transaction + journaliers ; disjoncteur 60 blocs / 100 tx / 250 FLOP | 6.2 | — |
| Canal de calcul (règlement de session) | 2 inclusions principales pour le cycle de vie coopératif, plus les appels de preuves et de litige ; les octets et la vérification croissent avec les tours ; séquestre = capacité réservée payée au mineur (pas de remboursement pour sous-utilisation, pas de frais de règlement) ; fenêtre de litige 7 j ≤ W de la DA = 14 j ; fenêtre de réponse à un litige 2 h ; top_up_escrow | 12.1 / 12.2 | D-0403 |
| Modèle de transaction / composabilité | compte + nonce u32 monotone (voies 2-D facultatives, non adoptées) ; UTXO natif non adopté ; composabilité de type opcode par une couche déclarative de conditions de dépense (façon Miniscript) + multisignature / mandataire / verrou temporel / HTLC ; rail latéral UTXO = option future de micropaiement | 6.3 / 6.4 | D-0401, D-0417 |
| Capacité calibrée de l'hôte | travail chronométré empirique ; HARD ≤ 90 % du plafond cumulé des (SKU,count) ; bail de sept jours | 7 | D-0433 |
| UnlockRate / Blackout | R_p² / <10 % pendant 86 400 blocs → révocation | 8 | — |
| T_lock | propre à chaque paire ; la valeur par défaut de 7 200 blocs FLOP, face à une durée de 3 600 s sur la chaîne de contrepartie, ne laisse aucun budget d'inclusion non alloué | 10 | — |

Les valeurs ouvertes ou non fixées mentionnées ci-dessus sont spécifiées sous forme d'emplacements numérotés à compléter dans
l'annexe E — Points ouverts de la spécification.

<small>Morceau 138 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### Annexe B — Sources

**Registres de décisions (MADR + journal des modifications ; chaque entrée indique son état) :**
Décisions v0.4 — `D-0401`..`D-0441` (consensus, DA souveraine, sessions, `model_hash`
mesuré, `G_n` mesuré, attestation native des validateurs, gouvernance, rotation par mise en jeu,
composabilité, mise en jeu des mineurs proportionnelle à la capacité, verrou de confiscation à la sortie de mise en jeu, équivoque corrélée, TOPLOC
obligatoire, TEE facultatif) + le journal des modifications v0.3 → v0.4.
Décisions v0.5 — `D-0501`..`D-0550` (périmètre des affirmations publiques, formats de transmission,
stockage payant, politique des validateurs, déblocage des attributions, acheminement des récompenses, calibration des paramètres, FCU, identité
des modèles, crédits de frais d'inférence et durée de la saison de l'ère T).

**Corpus de recherche** (chaque document porte l'ensemble complet de ses références) : le
répertoire `whitepaper/research/` est le fondement détaillé de chaque section ; les
paragraphes finaux *Justification et sources* de chaque section renvoient aux documents qui la concernent. Index transversal :
triz-issue-decomposition.md (articles rattachés à chaque ticket ouvert).
Contexte remplacé / revue critique :
yellowpaper-critical-review.md (audit de référence).
Spécifications de référence : spécification du protocole ·
spécification de la tokenomique · spécifications formelles.

**Littérature d'appui (veille 2025-26 ; ensemble complet dans le document TRIZ) :**

- *Consensus / finalité* — (in)sécurité de la plus longue chaîne hors PoW arXiv:2505.14891 · sécurité de la PoUW
arXiv:2405.19027 · BFT déterministe dans un DAG de blocs arXiv:2102.09594 · Shoal++ arXiv:2405.20488 ·
Lemonshark arXiv:2604.03974 · Ebb-and-Flow arXiv:2009.04987 · Aleph arXiv:1908.05156.

- *Économie de la PoUW* — équilibre de Pass et al. arXiv:2606.06700 · écart d'utilité (Pearl cuPOW)
arXiv:2606.04819 · PoUW à partir de produits matriciels arbitraires arXiv:2504.09971.

- *Inférence vérifiable* — VeriLLM arXiv:2509.24257 · SPEX arXiv:2503.18899 · EigenAI arXiv:2602.00182 ·
Optimistic TEE-Rollups arXiv:2512.20176 · TOPLOC arXiv:2501.16007.

- *TEE / intégrité des modèles* — Laminator arXiv:2406.17548 · Attestable Audits arXiv:2506.23706 · livre blanc
NVIDIA CC · documentation du noyau sur dm-verity · identité de modèle de Tinfoil.

- *SDC / dérive* — arXiv:2502.12340 · arXiv:2605.04213 · arXiv:2604.10390.

- *Composition* — Miniscript · Simplicity · Clarity · Marlowe · ressources Move arXiv:2004.05106 · UCAN.

- *HTLC* — MAD-HTLC arXiv:2006.12031 · He-HTLC ePrint 2022/546.

- *Collusion* — Calvano 2020 + arXiv:2504.05335.

<small>Morceau 139 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### Annexe C — Cycle de vie du mineur (de bout en bout)

Un parcours commenté du chemin honnête (informatif ; les règles normatives sont aux §4–§8 et au §12). Étapes
pour l'opérateur : `docs/onboarding/miner.md`.

| Étape | Ce que fait le mineur | § applicable |
| --- | --- | --- |
| C.1 Entrer | Engager la mise en jeu, calibrer le matériel, enregistrer la disponibilité des modèles | §6.1, §7 |
| C.2 Se mettre en service | Annoncer ses modèles ; les agents choisissent les mineurs hors chaîne | §12 |
| C.3 Établir | Session ouverte (open_channel / force_open → force_ack) | §12.1 |
| C.4 Servir | Diffuser les tours ; signature par tour + contresignature de l'agent | §12.1 |
| C.5 Réclamer | Publier la racine finale + le G_n agrégé + le dernier reçu mutuel | §12.1 |
| C.6 Clore | settle / force_settle → finalize / timeout / litige | §12.1 |
| C.7 Prolonger | top_up_escrow ; durée bornée ; enchaînement d'un mineur à l'autre | §12.1 |

**C.1 Entrer.** Engager ≥ l'exigence de mise en jeu propre proportionnelle à la capacité (§6.1) par
`miner_staking::register_miner(commission)` (la mise en jeu d'un mineur est uniquement une mise en jeu propre ; l'argument `commission` est
obsolète depuis D-0530) ; la sortie de mise en jeu est sous verrou de confiscation tant qu'une session, un litige ou un audit est ouvert. Mener à terme le banc d'essai chronométré du §7 (SOFT : pas de plafond d'inventaire ; HARD : borné par le plafond cumulé des
`(SKU,count)` attestés). Déposer la mise en jeu de capacité avant l'activation ; l'exécutant renouvelle le plafond de sept jours
à partir de canaris frais. Enregistrer chaque modèle servi par
`model_registry::register_miner(...)` et lier la racine mesurée (`set_measured_root` ; §3.3).

**C.2 Se mettre en service.** Les sessions sont ouvertes à l'initiative de l'agent et sont 1:1 ; un agent choisit un mineur hors chaîne
(`model_registry::find_best_miners`) et ouvre un canal. La découverte et la réputation en chaîne sont pour plus tard ; la
chaîne émet des signaux de réputation (`FailedAcks`) à l'intention d'un routeur hors chaîne.

**C.3 Établir.** Voie coopérative : après qu'une poignée de main RA-TLS a attesté l'enclave, l'agent appelle
`open_channel(miner, model_hash, measured_root, decode_policy_hash, precision, enclave_key, agent_key, sla, escrow, nonce, settlement_class)` ;
le séquestre est réservé et il **est** le prix. `settlement_class` est le mode de règlement de l'annexe F.3, fixé
pour ce canal. Un `force_open(...)` sans permission implique `SettlementClass::Standard` et place le
canal dans l'état `PendingAck { ack_deadline = now + AckWindow }` ; le mineur désigné accepte par
`force_ack(channel_id, enclave_key)`, où `enclave_key` est une clé de signature de session dont le pallet ne déduit
aucune provenance TEE. À défaut, `expire_force_open` rembourse en entier et n'enregistre `FailedAcks` que
si le séquestre ≥ `min_force_open_escrow_for_failed_ack`.

<small>Morceau 140 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**C.4 Servir.** Chaque tour utilise l'empreinte signée de la feuille de transcription et l'accumulateur de Merkle courant, définis uniquement
à l'annexe F.3 ; V3 est le format actuel de liaison à TOPLOC pour un canal qui porte un
marqueur `ChannelDecodePolicies`. L'agent vérifie la feuille et la racine cumulative, puis contresigne le tour
avec l'acquittement d'agent par tour de l'annexe F.3, avant d'accepter la sortie. Si l'agent refuse de contresigner, le mineur règle unilatéralement au
dernier reçu mutuel. La réattestation se répète tous les `k` tours (§12.1h).

**C.5 Réclamer.** À la clôture, le mineur publie la racine finale, le `G_n` agrégé et le dernier reçu mutuel dans
`settle`/`force_settle` ; `GnSink::validate_session_gn` contrôle la vraisemblance avant le paiement (§11.2).
Le paiement d'un canal n'alimente ni `WorkVesting`/`BlockRewards`, ni la récence pour le comité, ni la calibration (R11.2b).
Le chemin de règlement contrôle de nouveau la racine mesurée par rapport au registre.

**C.6 Clore.** `settle` (les deux signatures → paiement immédiat, pas de remboursement pour sous-utilisation) ; `force_settle` →
`finalize` (fenêtre de contestation de 7 j ≤ `W`) ; `timeout` (non-livraison → remboursement intégral, `φ=0`) ; clôture en échec
ou anticipée (répartition en trois, §12.1d) ; litige (fraude uniquement — bissection ; absence de réponse → verdict de fraude).

**C.7 Prolonger / enchaîner.** `top_up_escrow` relève le plafond de capacité réservée. Au-delà de `D_max`/`n_max`, rouvrir avec
une nouvelle poignée de main. La reprise après une panne en cours de session est bornée par les reçus (ne payer que le reçu cumulatif
contresigné le plus élevé ; la queue non acquittée est bornée par `MaxUnackedGn`) ; la reprise est une réouverture à neuf chez un autre mineur,
avec rejeu du contexte conservé par le client.

**Fondements :** miner-capacity-stake-calibration.md,
r2-payment-channel-sessions.md.

<small>Morceau 141 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### Annexe D — Carte des frais et des revenus

Une seule taxonomie **payeur → bénéficiaire → destination** pour chaque flux d'argent (résumé informatif des §4.2, §5.3, §9,
§11 et §12). Le *revenu des participants* (gains des mineurs et des validateurs) est nommé séparément de la *trésorerie du protocole*
(subvention Labs/Foundation) et des *dépôts remboursables* (jamais un revenu). L'émission est **émise** ;
les frais et les séquestres sont des **transferts** ; les brûlages et les sommes reçues par la Foundation sont des **destinations**.

<small>Morceau 142 — traduit à la main, sans achat.</small>

| Flux | Payeur | Bénéficiaire | Destination / brûlage |
| --- | --- | --- | --- |
| Émission de la récompense de bloc (ère 0 : 96 FLOP/bloc ; plancher de 3 FLOP/bloc à partir de l'ère 5) | émission du protocole | mineurs 75 % (72) · validateurs 10 % (9,6) · agents 10 % (9,6) · participants à la mise en jeu 5 % (4,8) | — |
| Répartition des 10 % des validateurs | (émission) | à parts égales par siège actif, sans prime de comité (R9.5) ; validator_reward_bond_ppt engagé et verrouillé, le reste liquide (R9.13) | — |
| Jambes des agents et de la mise en jeu (10 % + 5 %) | (émission) | comptes de pool souverains — pool des agents de 10 % + pool communautaire de mise en jeu de 5 %, verrouillé dans la durée (7 niveaux, aucun risque de confiscation, D-0530) ; la distribution en aval est en suspens (E.40) | — |
| Subvention de trésorerie du protocole (+16 FLOP/bloc à l'ère 0 ; divisée par deux, 16 → 8 → 4 → 2 → 1, avec la récompense) | émission du protocole | Labs 8 · Foundation 8 — pas un revenu de participant | prend fin au jour 3650 (ère 5), là où la récompense atteint son plancher ; 1 955 231 984 FLOP au total (315 359 999 blocs produits, 1..=315 359 999) |
| Frais d'inclusion sur la chaîne = frais de base + frais de longueur encodée + frais de poids ajusté | émetteur de la transaction | 100 % à l'auteur du bloc (tx_fee_author_share_percent_live, AllFeesToAuthor) ; pourboires à 100 % à l'auteur | brûlage de 0 % (tx_fee_burn_percent_live = 0 %, BurnFees, D-0529) |
| Règlement du séquestre de session | agent | mineur 85 % (inference_fee_miner_share_ppt) · validateurs 15 % (inference_fee_validator_share_ppt, dont audit_fee_split_ppm = 1 % finance le pool d'audit ; le reste des validateurs est réparti à parts égales par siège actif, sous forme de crédits financés et réclamables, pour le profil 1 de D-0545 ; les canaux anciens conservent leurs conditions d'origine) | — |
| Sous-utilisation d'une session (mesuré < réservé) | — | pas de remboursement — le séquestre est le prix | — |
| Non-livraison d'une session / fraude confirmée | (séquestre) | remboursement à l'agent | — |
| Pénalité de clôture en échec ou anticipée φ·(E−P) | (séquestre) | — | FLOP Foundation (FLOPFoundationAccount, sans brûlage selon D-0529), jamais le mineur |
| DA éphémère (rapports d'attestation, preuves, transcriptions, entrées-sorties) | — (conditionnée au chemin) | — | gratuit |
| Dépôt anti-abus des poids sous bail en DA, octets × DepositPerByte | éditeur | retenu, rendu en entier à l'élagage ou au retrait — jamais un revenu | — |
| Frais par octet de la DA du protocole et des modèles (§5.3) | — | — | aucuns — devoir de validateur financé par la part de récompense |
| Stockage applicatif payant (§5.4) | payeur de la réservation | validateurs assignés par le protocole, au tarif d'époque : mise en place par écriture après les reçus d'activation, plus la capacité réservée à durée fixe, libérée par époque selon l'état d'audit et de point de contrôle | ferme (*take-or-pay*) : la suppression libère de la capacité à réutiliser, ne rembourse jamais ; durée restante transférable ; recours distincts en cas de faute ; ni émission ni brûlage de frais de service |
| Récupération applicative payante (§5.4) | lecteur ou payeur autorisé | validateurs qui servent, par bons cumulatifs de voie de service signés par le payeur, sur les écritures activées, les octets acquittés et les demandes | provision inutilisée remboursée ; ni émission ni brûlage de frais de service |
| Dépôt de métadonnées du stockage payant / garantie du fournisseur | payeur / validateur | retenues distinctes, jamais un revenu de service | libération / sort réglé sur faute objective, selon E.54 |
| Produit des confiscations (tous les chemins de faute) | opérateur confisqué / parrain | FLOP Foundation (FLOPFoundationAccount) | brûlage de 0 % (transfert de 100 %, D-0529) |
| Cascade des pertes de confiscation | opérateur confisqué (+ tout parrain E.32 qui le soutient ; délégation par des tiers interdite selon D-0530) | d'abord la mise en jeu propre de l'opérateur, puis les éventuels parrains E.32, au taux de la faute | Foundation (FLOPFoundationAccount) |

Les frais de base convertissent le poids de base de l'extrinsèque avec `WeightToFee` ; les frais de longueur encodée utilisent
`tx_length_to_fee`, et les frais de poids ajusté appliquent le multiplicateur de frais
ciblé (plancher 1) au `WeightToFee` du poids de l'appel, à l'aide de
`tx_weight_to_fee`. Le pourboire s'ajoute aux frais d'inclusion. Le
prix du travail d'inférence de `flop-poui`, `(base+priority)·gflops/1000·precision_mult` (§4.2), est une charge
distincte. Selon D-0529, le brûlage des frais de transaction à l'échelle du protocole est de 0 % (`BurnFees = 0`), et 100 % des frais
d'inclusion et des pourboires vont à l'auteur du bloc (§9.1 R9.6).

**La table de correspondance constantes du runtime ⇄ SDK / explorateur** et le nettoyage restant du schéma de l'indexeur
(`reward_distributions` `burn_share`/`treasury_share`/`staking_share` face aux
`miner_share`+`validator_share` émis) sont suivis comme un nettoyage d'implémentation, non comme une décision de protocole.
Provenance : `D-0435`, `D-0408`, `D-0403`, `D-0412`, `D-0407`, `D-0409`, `D-0421`, `D-0529`, `D-0530`,
`D-0531`. Fondements :
fee-design.md, miner-validator-economics.md,
agent-token-economics.md.

<small>Morceau 143 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### Annexe E — Points ouverts de la spécification

Chaque valeur, définition ou mécanisme non résolu a une fiche numérotée : **ce qui** doit être spécifié, une
**valeur provisoire** sur laquelle modéliser en attendant la ratification, sa ou ses sections de **rattachement**, et la décision ou la tâche
**bloquante**. Étiquettes : `[TBD]` valeur ou définition absente · `[RATIFY]` proposé, en attente de validation ·
`[PLANNED]` décidé, pas encore câblé. Pour clore un point : écrire la valeur dans sa section de rattachement, puis supprimer
la fiche (les numéros clos sont retirés, non réutilisés).

**E.8 — Plancher couplé à la valeur `k` + cadence de réajustement `[TBD]`.** Fixer `k` dans `effective_minimum_stake = max(baseline, k·V_booked)` ainsi que sa cadence de réajustement par la gouvernance. *Valeur provisoire :* `k ≥ m·κ/(θNσδ)` ;
réajustement à cadence lente à partir des `D₂`/`n_eff` de l'indexeur. Rattachement : §11, §15.2. Bloqué par : #556.

**E.9 — Grandeurs de la piste de gouvernance `[RATIFY]`.** Valider les valeurs de la piste `protocol_upgrade`.
*Valeurs provisoires :* `min_support` linéaire de 50 % → 15 % de `ActiveIssuance` ; période de décision de 28 j ; préparation / confirmation
2 h / 24 h ; dépôt de décision élevé en FLOP, grandeur à déterminer (le runtime porte actuellement 100 000 FLOP) ;
verrou temporel d'entrée en vigueur de 14 j
(`protocol_upgrade_enactment_timelock`), face à la règle de lecture du §1.2
selon laquelle l'entrée en vigueur dure plus longtemps que les 21 j de sortie de mise en jeu des validateurs — valider la valeur ou la règle.
Rattachement : §14.1. Bloqué par : #681.

**E.22 — Réservation agrégée + dérive statistique + mesure tenant compte du cache `[PLANNED]` (M6/M13).**
Le nombre de canaris rapides, les paquets chronométrés, la cadence de bail et de renouvellement, le superviseur de redémarrage, l'expiration, l'invalidation
de l'empreinte multi-GPU et le dépôt avant activation sont en service sous D-0433 ; la réservation de capacité à l'échelle du mineur
sur des canaux qui se chevauchent est R7.1e (D-0542). Restent : la couverture glissante par le travail éligible et la
rétrogradation automatique en cas de dégradation ; l'acquisition canonique de l'empreinte en production ; les jeux de données de vraisemblance MLPerf
par SKU ; et un témoin de préfixe en cache lié à la preuve, pour que le préremplissage réutilisé d'un prompt ne soit pas facturé de nouveau.
SPEC-026 applique les rejets au plafond, les remises EWMA cosignées, la réputation et la confiscation uniquement pour la fraude sur
les temps. Rattachement : §4, §7, §13.1. Décision : D-0433. Bloqué par : #1822 ; témoin de cache #1153.

**E.23 — Économie du séquestre minimal / de la réservation cautionnée `[TBD]` (A10).** Le nombre de canaux de poussière est borné par le
plafond de réservations par identité et par le plancher `min_force_open_escrow_for_failed_ack`,
mais la tarification générale d'un séquestre minimal ou d'une réservation cautionnée n'est pas spécifiée. Rattachement : §13.5.
Bloqué par : #440.

<small>Morceau 144 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.24 — Analyse du jeu d'ordonnancement / de la MEV `[PARTIAL]` (V7).** La garde stricte du litige et la garde non stricte de la
finalisation commutent à tête finalisée fixée ; l'exposition résiduelle du chemin de règlement forcé est ≤ un séquestre. Lier
le mode de règlement dans le reçu signé, ou définir une priorité entre les chemins du protocole, supprime le choix. Le même
choix est ouvert à l'agent : G.1 admet `force_settle` de l'une ou l'autre partie. À l'ancien taux
provisoire (`rate_G` d'une unité de base, encore utilisé par les canaux à terme et les canaux au comptant antérieurs à D-0554), `P` vaut
`n + ΣG_n` unités de base, si bien que même 10¹⁰ `G_n` (des dizaines de millions de jetons sur un modèle de classe 70B) paient
10⁻⁸ FLOP, et qu'un agent qui refuse de cosigner récupère pour l'essentiel `(1−φ)·E` d'un canal utilisé,
contre l'intention de R12.1a. D-0554 tarife les canaux au comptant au taux du registre, ce qui réduit
cet écart au séquestre inutilisé. Restreindre l'appelant unilatéral,
lier le mode de règlement à l'ouverture, ou relever le tarif à une grandeur qui couvre les coûts, fait partie de ce
point. Le
`maxDelay` opérationnel, l'application de FOCIL et la liaison au chemin restent ouverts. Rattachement : §12.1, §13.2. Bloqué par : #445, #1610
(calibration du tarif).

**E.27 — Prolongation de la durée maximale de session + câblage de la cadence de réattestation `[PARTIAL]`.** La borne de cadence
`k ≤ min(Bond/v_turn, T_tcb/t_turn)` est spécifiée ; la prolongation sur place de la durée maximale et la cadence de
réattestation ne sont pas encore câblées. Rattachement : §12.1, annexe C. Bloqué par : #682 (SPEC-025).

**E.41 — Plafond de l'ensemble actif face à la borne des autorités BABE `[RESOLVED]`.** D-0437 ratifie
`validator_active_set_cap` = 1 000. Résolu par l'option (a) (D-0526) :
`MAX_ACTIVE_VALIDATORS` et `MaxAuthorities` sont portés à 1 000, de sorte que chaque validateur actif est une autorité de
production de blocs BABE. La finalité AlephBFT reste sous-échantillonnée au comité de 100 membres conditionné à la PoI
(`finality_committee_size` = 100, `AlephMaxCommittee` = 100).
La borne de stockage de `ActiveValidators` est alignée, de `ConstU32<10_000>` à `ConstU32<1_000>`, la
compatibilité de décodage étant vérifiée par rapport à l'encodage SCALE antérieur. Rattachement : §15.5, §15.4. Décisions : D-0437, D-0526. Clos : #1393.

<small>Morceau 145 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.42 — Modèle de capture des sièges du comité `[TBD]`.** Établir une borne de capture pour le tirage uniforme
sans remise de R15.4a parmi des sièges disponibles égaux. Le modèle doit prendre le nombre de sièges comme variable de sûreté
d'AlephBFT et couvrir les petits viviers éligibles, le fractionnement d'identités, les tirages répétés et l'influence sur la graine. Conserver comme cas de régression les 40 identités byzantines de mise en jeu 1 face à 61 identités honnêtes de
mise en jeu 3, avec un tirage de 100 sur 101 : la mise en jeu byzantine agrégée est `40/223 ≈ 17.94%`, alors que chaque
tirage contient 39 ou 40 sièges byzantins. *Valeur provisoire :* pas de passerelle mise en jeu agrégée / loi binomiale ; la conformité
exige une prémisse stricte de `<⅓` de sièges byzantins, justifiée séparément.
Spécifier aussi le repli d'amorçage sans aucune tâche, le vivier de tâches non vide mais trop petit, et une réponse
minimale sûre du comité ; une borne en `N=100` ne peut pas s'appliquer silencieusement quand l'implémentation renvoie moins de sièges.
Rattachement : §2.3, §13.2, §15.4. Bloqué par : une nouvelle décision de consensus, l'analyse exacte de l'échantillonneur, la politique pour le
cas trop petit et l'amorçage, et un témoin formel. Suivi : #848.

**E.43 — Passerelle de bout en bout entre vérification et erreur `[TBD]`.** Spécifier et tester le protocole d'engagement, de défi et
d'ouverture qui relie le détecteur empirique et la formule de projection de TOPLOC au règlement : liaison du vecteur
d'activation, couverture des étapes de décodage liée aux `h_ids` facturés, aléa du défi postérieur à l'engagement, vérification de l'ouverture, distributions selon la quantification et le backend,
attaques adaptatives, publication en DA, sélection des audits et arbitrage. Énoncer des termes d'erreur conditionnels ; n'utiliser un
produit qu'avec une indépendance conditionnelle justifiée. *Valeur provisoire :* la présence d'un artefact consigne une prétention, mais
n'établit ni l'exactitude de l'exécution ni un taux cryptographique de fausse acceptation. Rattachement : §3.2–§3.5, §12.1,
annexe F. Bloqué par : la conception du protocole, la matrice adverse et le test de conformité de l'implémentation à la preuve. Suivi : #1493.

**E.44 — Éligibilité au crédit de travail coopératif `[PARTIAL; future activation/recovery TBD]`.**
La disposition confirmée, à paiement seul, supprime tout nouveau crédit public à chaque
versement de canal du profil actuel, y compris la finalisation unilatérale et l'annulation pour DA. Des régressions sur le runtime
de production exercent une coalition payeur + mineur autofinancée ou liée, avec des clés SOFT ordinaires, des signatures
valides et des montants fabriqués plausibles, le rejeu, des preuves discordantes et une fraude différée.
Les signatures, l'appartenance de Merkle et l'égalité des sommes prouvent l'accord et l'arithmétique, non l'exécution prétendue.
Les rapports sur un canal clos sont rejetés ; les rapports en double ne font pas récupérer de paiement et ne modifient pas l'état de récompense ni de récence.
Le crédit historique et les récompenses émises sont préservés, sans reprise implémentée. Une activation future
exige encore des preuves d'exécution auditables de façon indépendante et définitives, la qualité pour contester et les délais de contestation, la conservation
d'une garantie recouvrable, et la correction ou la récupération du crédit et des récompenses historiques ainsi que de l'éligibilité.
L'identifiant de décision distinct et le lot public exact attendent l'approbation du responsable. Rattachement : §3.6, §9, §11.2, §12.1,
§15.6. Suivi : #2375 ; le confinement à paiement seul de #1494 est achevé. Preuves privées : observations du runtime.

<small>Morceau 146 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.45 — Modèle d'incitation à la contestation effective `[TBD]`.** Définir les joueurs, les utilités, les récompenses et les
coûts des contestataires, le comportement de coalition et de corruption, l'horizon d'exposition, la garantie recouvrable et la réservation à l'échelle du mineur
sur les canaux simultanés. Développer `p_effective` en événements de disponibilité, de sélection, d'inclusion, d'arbitrage
correct et de recouvrement, chaque facteur étant conditionné à tous les événements antérieurs, sans hypothèse
d'indépendance ni de Markov. *Valeur provisoire :*
`total_profitable_exposure < p_effective × collectible_penalty` est un budget de dissuasion conditionnel, neutre au
risque, non un théorème d'équilibre unique ou d'absence de fraude. Rattachement : §3.5, §6.1, §11.3, §12.2. Bloqué par :
un modèle de gains ratifié ; la réservation agrégée est R7.1e. Suivi : #1495. Borne d'exposition directe
proposée : E.62.

**E.46 — Preuves de capacité directe / de session `[PENDING; PARTIAL EVIDENCE]`.** Ce mécanisme reste ouvert.
Des jeux d'essai internes, contrôlés par rapport au code source, reproduisent les octets SCALE exacts pour les tailles d'ensemble actif et de quorum directes prises en charge,
et pour le règlement coopératif ou unilatéral aux limites de tours et de chemin, un lot dont le dernier élément est dupliqué, la publication de preuves
TOPLOC et les appels de litige. Ils comprennent les index de pallet et d'appel du runtime, le cadrage v5 nu et v4 signé,
les champs de signature et d'extension, les préfixes de longueur compacts, les références DA, les empreintes, les enveloppes Normal et Operational
configurées, et les poids facturés. Le poids direct est un bouchon identifié, non mesuré par banc d'essai ; les poids de session ne
sont paramétrés ni par la longueur du chemin ni par la recherche de doublons. La compilation des bancs d'essai du runtime réussit désormais dans toutes les
variantes du runtime, mais aucune exécution de banc d'essai, aucun poids `flop-poui` dédié ni aucune empreinte de runtime ne sont revendiqués. Il n'existe
ni matrice de réseau divulguée ni journal brut. Les diagnostics détaillés des échecs et leur reproducteur restent
privés tant que le mécanisme est en attente ; le résumé public ne consigne que la portée bornée et les limites
des jeux d'essai. D-0502 propose de retirer du profil v0.5 les chiffres de 125 000 o, de 96/128 transactions, de 48/64 cycles de vie et de
finalité en moins d'une seconde ; la ratification est en attente. Rattachement : §2.2, §5.2–§5.3, §12.1,
§15.6 ; preuves : prepublication-evidence.md. Bloqué par : exécuter les
bancs d'essai du runtime, générer des poids dédiés, et exécuter la matrice consignée
comité / topologie / pertes / charge / charge conjointe / fautes, avec les résultats négatifs et de reprise. Suivi : #1496.

<small>Morceau 147 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.47 — Modèle de disponibilité de la DA et de protection contre le *grinding* `[TBD]`.** Spécifier la protection contre le *grinding* de l'assignation par engagement
(l'assignation des fournisseurs du stockage payant tire déjà un aléa BABE différé après l'ouverture, §5.4 ; l'assignation de la DA du
protocole reste dérivée de l'engagement), la diversité des opérateurs et des domaines de défaillance, les limites par éditeur,
les délais d'audit et de réparation, la bande passante de réparation, une borne supérieure de `lease_end` sous prolongation gratuite par des tiers, la
résolution d'un audit encore en cours quand son blob est retiré ou élagué, et le budget cumulé de
stockage et de rétention sur tout le cycle de vie session + contestation. Distinguer la fraîcheur du registre,
le succès de l'audit et la reconstruction effective. *Valeur provisoire :* la DA des validateurs supprime la garde par le seul mineur ;
la disponibilité reste conditionnée au seuil et aux hypothèses de réparation énoncés. Rattachement : §3.5, §5.3, §13.0,
annexe F. Bloqué par : le modèle de défaillance, l'analyse du *grinding* et le test de reprise sur le cycle de vie. Suivi : #1497.

**E.48 — Conformité des paires HTLC inter-chaînes `[TBD]`.** Spécifier les identifiants exacts de chaîne et d'actif,
la liaison au participant ou au destinataire et au verrou de hachage, le détenteur de la préimage et son chemin de révélation, l'orientation et les marges des délais d'expiration,
les hypothèses de finalité et d'inclusion à temps par jambe, la reprise après défaillance du relais, et la prémisse de frais et d'inclusion
qu'exige `HtlcIncentives::collusion_deterred`. Les preuves de clôture doivent exercer les deux jambes sous le
profil ratifié et consigner les horodatages, les identifiants de finalité et les entrées brutes hachées de RPC et de journaux. *Valeur provisoire :*
la conservation sur la jambe FLOP et l'exclusion mutuelle entre encaissement et remboursement sont prises en charge ; à la publication initiale,
le statut de chaque paire et de chaque sens implémentés est **cible seulement**, les contre-exemples de perte ou de blocage
entre jambes étant conservés dans les preuves de la paire. La conformité des paires
reste **PENDING** et ne doit pas être présentée comme une garantie déployée. Rattachement : §10. Bloqué par :
la conception des paires de chaînes, l'implémentation et les preuves de clôture. Suivi : #1498.

**E.49 — Modèle de demande indépendante et de valeur en risque `[TBD]`.** Modéliser les coalitions mineur + agent + validateur,
le travail authentique fait pour soi-même, le recyclage des récompenses, les ruptures de subvention, la panne d'audit, un prix du FLOP défavorable, la concentration
de la propriété ou du contrôle chez un attaquant, et l'exposition agrégée en actifs externes. Séparer la demande autorisée par le protocole
de la demande économiquement indépendante, et l'amorçage légitime de la demande fictive rentable.
*Valeur provisoire :* aucune déduction de demande externe à partir d'un reçu payé cosigné ; la sécurité couplée à la valeur reste
conditionnée à E.8/E.35 et aux distributions de genèse et de récompense non résolues, E.38–E.40. Rattachement : §9, §11, §12.3,
§15. Bloqué par : la simulation des gains de coalition et la divulgation des distributions d'entrée. Suivi : #1824.
Borne d'exposition par mineur proposée : E.62.

**E.50 — Portée d'une mise à niveau arbitraire du runtime `[TBD]`.** Définir l'hypothèse de code approuvé et de gouvernance sociale
pour le `set_code` de Root, y compris la revue, la publication, la vérification par les votants, le traitement des urgences, et les garanties qui
survivent au remplacement arbitraire du bytecode. *Valeur provisoire :* les gardes de paramètres du runtime actuel, l'état sans sudo
et les invariants formels de mise à jour ne valent que pour le runtime approuvé et les appels modélisés. Rattachement : §9.3, §14.
Bloqué par : le modèle de menace de la gouvernance et la politique de revue des mises à niveau. Suivi : #1499.

<small>Morceau 148 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.51 — Liaison opérationnelle du format canonique de transmission `[PARTIAL]`.** Les formats d'octets, les décodeurs stricts,
les étiquettes de domaine et de version, l'aiguillage explicite par feuille et les vecteurs inter-langages sont fixés. Restent : les producteurs
de tâches de production et les consommateurs validateurs ou oracles doivent dériver `task_hash` v1 de la genèse du déploiement,
de l'agent, du nonce, du modèle, de la charge utile et des entrées d'engagement, et rejeter une valeur discordante fournie par l'appelant ; les canaux antérieurs à E.51
qui reprennent et les points de contrôle stockés doivent conserver leur ancien profil de reçu, tandis que les nouveaux canaux restent en v1 uniquement.
La porte de présence de R3.1 est l'enregistrement `submit_toploc_evidence` au niveau du canal (F.6), contrôlé à
`settle`/`force_settle` quelle que soit la version de feuille ; une feuille V2 sous un marqueur de politique de décodage satisfait
la présence mais non la liaison par tour. Les hôtes SDK refusent une feuille V2 porteuse de TOPLOC (#1404) ; la question de savoir si le
runtime continue d'accepter V2 sous une politique épinglée est la décision #1594.
*Valeur provisoire :* le rail direct traite `task_hash` comme un H256 opaque, et la sélection du reçu n'est sûre que si
le marqueur de profil du canal survit à tout le chemin de reprise et de point de contrôle. Rattachement : §3.6, §12.1, annexe F.
Bloqué par : le câblage du producteur au validateur et les tests inter-versions de la reprise au règlement. Suivi : #1500.

**E.52 — Câblage de la porte de vivacité par la vérification `[PLANNED]`.** R15.4c est ratifié (D-0439), mais le runtime
rafraîchit encore `LastVerifiedWork` à partir du crédit du prouveur (`ValidatorWorkRecorder` sur `OnProofVerified`, avec
`who` = le mineur) et de rien d'autre ; aucune tâche n'est émise par le protocole (`issue_audit` et les tâches fantômes sont
réservés à root) et il n'existe aucun client d'attestation pour validateur. La garde de source #3272 conserve la télémétrie du prouveur,
mais l'exclut des deux sélecteurs de comité et du classement de rotation ; elle ne fournit pas de crédit de tâche
acceptée et n'établit pas le déploiement. Câbler les écrivains distincts de tâches acceptées (signataires des lots
d'attestation, signataires du quorum TOPLOC ou d'escalade, réponses aux audits DA, ouvertures de litige par des validateurs), faire lire
le signal de tâche par le plancher de rotation, ajouter l'émission par fenêtre de défis à réponse
connue (jeu d'essai dans le runtime ou la genèse ; `da_registry::issue_audit` ne peut pas la servir — il rejette quand aucun
blob n'existe) et son paramètre, et consigner le choix de nommage du stockage (un renommage est un changement de clé de stockage :
test de compatibilité de décodage).
*Valeur provisoire :* tant que ce n'est pas câblé, la garde de source #3272 maintient à faux l'éligibilité primaire par les tâches et utilise le
repli d'amorçage sans aucune tâche de E.42, explicite et signalé par un avertissement (mise en jeu seule). Le crédit du prouveur ne peut pas mettre fin à cet
état d'amorçage. La qualification de la source et le déploiement réel restent des portes distinctes ; la correspondance Quint est différée par l'utilisateur et les garanties de confiance du comité restent TODO. Rattachement : §2.3, §15.2–§15.5, annexe H.
Bloqué par : #1552 (runtime), #1554 (client d'attestation).

<small>Morceau 149 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.53 — Voie des contrôleurs par réexécution `[PLANNED]`.** R3.5d est ratifié (D-0439), mais dans le contrôleur TOPLOC
livré, c'est chaque *validateur* qui réexécute le préremplissage (exécuteur GPU de `toploc-checker.ts` ; quorum `report_toploc_mismatch`
sur des distances recalculées par les validateurs). Spécifier et câbler le registre des contrôleurs, indexé par l'identité de mineur
calibrée (empreinte matérielle attestée + mise en jeu de capacité, §2.4), et sa caution, l'assignation par VRF pondérée par la mise en jeu
de trois contrôleurs d'empreintes distinctes par tour échantillonné ou contesté (capture ≤ `q³`),
la recontestation d'une acceptation unanime par un tirage disjoint, avec perte de la caution en cas de renversement, les champs de verdict portés
par `report_toploc_mismatch(_claim)` (preuve d'assignation, référence de la caution, distance signée sur
l'engagement), la vérification côté validateur avant de cosigner, l'escalade pour tout résultat non unanime ou
indisponible (§12.1), le niveau FACULTATIF de verdict attesté par TEE, et le paiement des contrôleurs par
`claim_audit_fee`, lié à l'assignation. Restent aussi ouverts : le verdict doit-il s'engager sur une valeur
recalculée, puisque `q³` borne la capture des sièges mais non le taux d'acceptation d'un contrôleur dont le verdict ne
dépend pas de la réexécution (yellowpaper#3) ; et des empreintes distinctes deux à deux épuisent-elles les
« opérateurs distincts » de R3.5d (yellowpaper#13). *Valeur provisoire :* les validateurs réexécutent ; ni caution ni indépendance
entre contrôleurs. Rattachement : §3.5, §12.1, §15.6, annexes F/G. Bloqué par : #1553.

**E.55 — Contrat canonique de devis et de découverte avant session `[PLANNED]`.** Définir un devis de canal de calcul hors chaîne,
versionné et signé, et un jeu d'essai public de conformité `quote → open_channel → receipt`.
Rattachement : les interfaces des SDK de canal de calcul en Rust et en TypeScript, avec leur liaison au format de transmission dans l'annexe F.
Les `StandingOffer` / `SessionOffer` v1/v2 existants lient le mineur, l'empreinte du modèle, la précision, le séquestre
minimal, les bornes de service, l'indication de capacité, l'expiration, le nonce et d'éventuelles conditions à terme ; c'est une offre d'ouverture,
non un devis de coût reproductible d'un fournisseur à l'autre. Le contrat complet doit lier aussi le profil de mesure,
les hypothèses d'entrée, de contexte, de sortie et de cache, le niveau de vérification et de règlement, le `G_n` attendu, le séquestre réservé
et le montant à payer attendu dans une unité de base explicite, les frais de transaction, et toute conversion externe d'affichage.
Tant que ces champs n'ont pas de correspondance canonique, les routeurs conservent les unités de la source et s'abstiennent de classer
les fournisseurs entre eux. Bloqué par : #1597 (`G_n` reproductible en contexte long) et #1586 (formation du prix de réservation).
Suivi : #1825.

<small>Morceau 150 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.56 — Garde d'exclusion par rotation pour les petits ensembles `[PARTIAL; policy TBD]`.** Le confinement dans le runtime est implémenté :
`pallet_validators` applique `validator_min_active_validators` =
4 au désenregistrement volontaire, à la mise à l'écart, à l'exclusion et à la rotation (`ensure_can_remove_from_active`), plafonne l'exclusion
par rotation par `validators_to_eject` = 50,
`validator_rotation_churn_percent` = 10 % et
`validator_min_scored_samples` = 3, et, au plancher, confisque et met sur liste noire immédiatement une
faute prouvée, tout en différant le retrait du siège jusqu'à ce que la rotation promeuve des remplaçants. Restent ouverts :
le rapport du plancher avec la cohorte de lancement d'amorce (20–50 sièges, D-0507) et avec la prémisse de sûreté du comité
de E.42, et la question de savoir si un lot d'exclusions qui atteint le plancher est sauté ou tronqué sous la
resélection classée par mise en jeu de D-0539 (R15.5), qui remplace la proposition D-0508. *Valeur provisoire :* le plancher de
4 validateurs est une garde contre le vidage, non une preuve de sûreté du comité pour `N=100`. Rattachement : §15.5. Bloqué par : la
resélection de D-0539 remplaçant `do_rotate`, et l'alignement sur E.42. Suivi : #1792,
#1711 ; confinement #1727 achevé.

**E.57 — Sortie de mise en jeu des validateurs face au cycle de vie des litiges `[TBD]`.** Énoncer un seul membre de droite pour la borne de
sortie de mise en jeu des validateurs, et mettre le §15.7, V11 et l'annexe I en accord avec lui et avec le runtime. D-0419 ratifie
le gel tant qu'un litige est ouvert pour toute la mise en jeu ; le gel côté validateur n'est pas câblé, et, avec la durée de vie maximale d'un litige
à bissection en plusieurs tours de R1.2a, `D + (2·⌈log₂ n_max⌉ + 2)·R = 763,200` blocs (`8 d 20 h` pour
`n_max = 1,024`, `R = 2 h` ; elle remplace l'ancienne borne à un seul tour, `7 d + 2 h + 2 h = 7 d 4 h`),
la composition séquentielle avec la rétention DA `W` (`14 d` = `1,209,600` blocs) donne `W + 8 d 20 h = 22 d 20 h`
(`1,972,800` blocs), ce qui dépasse `validator_unbonding_blocks` =
`21 d` (`1,814,400` blocs) de `1 d 20 h` (`158,400` blocs), alors que le couplage du §1.2 (`763,200 ≤ W`)
borne le cycle de vie par `W` (`14 d < 21 d`) quand il commence pendant la rétention. Définir le
« cycle de vie des litiges » des validateurs (lot d'attestation, audit DA, quorum de discordance) et son horloge de départ. *Valeur provisoire :*
le validateur s'en remet au délai de 21 j ; aucune prétention de conformité sur la sortie de mise en jeu pendant un litige, côté
validateur. Rattachement : §1.2, §13.2 V11, §15.7, annexe I. Bloqué par : une décision choisissant le gel (modification du pallet) ou
la marge (valeur ou composition), consignée sous un D-id qui remplace la jambe validateur de D-0419. Suivi : #1607.

<small>Morceau 151 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.58 — Taille du comité et anticipation de la graine `[TBD]`.** D-0539 vise un comité de 200 sièges tiré
uniformément parmi les sièges disponibles. Avec une part de 15 % de mauvais sièges (byzantins plus hors ligne), la borne de capture
annuelle est ≤ 1,4e-9 à 200 sièges et ≤ 1,31e-2 à 100 (`ValidatorSetV2`). AlephBFT n'a pas été démontré à 200
sièges avec des blocs de 1 s. Par ailleurs, l'anticipation `δ` de R15.4b doit couvrir l'établissement des connexions d'aleph-node
vers le comité suivant, et la longueur `k` de sa fenêtre fixe le nombre d'auteurs consécutifs qu'un adversaire doit
contrôler pour connaître la graine à l'avance. *Valeur provisoire :*
`finality_committee_size` = 100,
`committee_seed_lookahead_blocks` = 60 blocs (établissement des connexions
pas encore mesuré) et `committee_seed_window_blocks` = 10 blocs
(pas encore ratifié). Le repli sur l'aléa d'époque de R15.4b ne s'applique qu'aux fenêtres sans sortie VRF
capturée, genèse comprise. Rattachement : §2.2, §15.4. Bloqué par : un banc d'essai en WAN de la latence des tours
d'AlephBFT à 100, 150 et 200 sièges avec des blocs de 1 s, et un temps d'établissement des connexions mesuré, consignés sous un
D-id.

**E.59 — Seuils du SLA de siège, marges de resélection et mode dégradé `[RATIFY]`.** R15.5 et R15.5c
fixent les mécanismes ; leurs valeurs sont ouvertes :

- la marge de surenchère `h` et le plafond de remplacements par session ;

- la fenêtre de SLA, et les seuils de production de blocs, de signature des justifications, de battement de cœur, de DA et de
vérification ;

- le nombre de fenêtres en échec qui met un siège à l'écart, et la durée de la mise à l'écart ;

- la durée de mise à l'écart prolongée qui force la sortie de mise en jeu ;

- la destination des parts de récompense perdues ;

- les paliers de mode dégradé (sièges disponibles rapportés à des multiples de la taille du comité), les
règles d'exclusion du vivier du comité par palier, le quota d'admission par siège en DA et en stockage payant, et
l'hystérésis de rétablissement des quotas ;

- le chemin de réserve, de nouvelle preuve et de probation d'un siège exclu.

*Valeur provisoire :* les valeurs par défaut de la proposition — `h` = 2 %, un plafond de 1 % du plafond par session, des fenêtres
d'un jour, 3 fenêtres en échec sur 7 pour la mise à l'écart, 30 j de mise à l'écart prolongée, des paliers à 3× le comité et à la
taille du comité. Aucune prétention de conformité sur aucune valeur. Rattachement : §9.1 R9.5, §15.5. Bloqué par : un D-id ratifiant
les valeurs.

**E.60 — Reprise en bande d'un blocage de la finalité `[PLANNED]`.** Un comité qui ne peut pas finaliser sa session
ne peut pas être remplacé en bande, parce que la session suivante ne commence qu'après la finalisation de la session en cours.
Ni l'exclusion de R15.4d ni la resélection de R15.5 ne peuvent agir pendant le blocage. Candidats :

<small>Morceau 152 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

- un délai de blocage, après lequel les nœuds honnêtes abandonnent la session et dérivent un comité d'urgence
du seul dernier état finalisé ;

- un comité d'urgence plus grand.

L'un comme l'autre exige une règle d'abandon de session qui empêche deux comités de finaliser des blocs contradictoires.
*Valeur provisoire :* le mode sans échec à `max_finality_stall`, puis la procédure de point de contrôle (§13.4 F1). Rattachement : §13.4,
§15.4. Bloqué par : un modèle Quint de l'abandon et du nouveau tirage en asynchronie, et une conception pour aleph-node,
consignés sous un D-id.

**E.61 — Calibration des pénalités, classes de faute DA et part du rapporteur `[RATIFY]`.** D-0539 exige
des preuves objectives pour chaque ligne du §11.3. Les valeurs suivantes sont ouvertes :

- la fraction pour équivoque isolée ;

- les lignes de vivacité, que l'échelle de SLA de R15.5c doit remplacer par la perte de récompense et la
mise à l'écart, en ne confisquant qu'une panne corrélée au-dessus d'un seuil, selon une courbe plafonnée ;

- les classes de faute DA et leurs pénalités : faute de fragment déclarée, audit manqué avec escalade,
réparation manquée, blob irrécupérable, et sortie avec des obligations ouvertes ;

- des audits émis par le runtime auxquels répond une ouverture vérifiable par rapport à l'engagement, au lieu d'une
réponse connue émise par root ;

- les fautes de mémoire payante, qui attendent E.54 et E.47 ;

- la question de savoir si une part du produit des confiscations récompense celui qui soumet une preuve objective. Cela modifierait
D-0529.

*Valeur provisoire :* les valeurs actuelles du §11.3 et
`da_serve_or_slash_percent`, avec 100 % du produit versé à
`FLOPFoundationAccount`. Rattachement : §5.3 R5.3b, §11.3, §15.7. Bloqué par : un D-id ratifiant les valeurs et les
classes.

<small>Morceau 153 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.62 — Exposition des mineurs bornée par la mise en jeu (D-0549) `[RATIFY]`.** Appliquer R3.5b directement, et non
par l'intermédiaire de la capacité calibrée : n'admettre une nouvelle exposition pour le mineur `i` que tant que `exposure_i + new ≤ L_i / k`,
et refuser à échec fermé sinon. `exposure_i` est le gain extractible cumulé de la coalition déviante avant que
la révocation ne prenne effet, chaque gain étant compté une fois : séquestre réclamable, calcul économisé, part directe PoUI
du pool d'émission, déblocages d'attribution de R8.7, compléments de prix à terme, et dettes de remboursement ou de SLA évitées. `L_i`
est la confiscation que la coalition supporte réellement, verrouillée jusqu'à l'arbitrage final et au recouvrement. `k` se situe dans
la bande `m·(1 − p·(1−r))/p ≤ k ≤ μ/q` (détection `p`, multiple de pénalité `m`, gain conservé `r`, taux de fausse
confiscation des honnêtes `q`, marge honnête `μ`) ; à `p = 0`, aucune caution ne dissuade : un plancher de détection du protocole est donc un
préalable. S'il était ratifié, ce point absorberait les parties réservation et gains de E.22, E.45 et E.49, et
ne remplacerait le rôle de la calibration dans le §6.1 et le §7 qu'une fois remplacée la base d'indépendance des contrôleurs
de R3.5d. *Valeur provisoire :* la mise en jeu proportionnelle à la capacité du §6.1 et les portes de calibration du §7, en vigueur. Rattachement :
§3.5, §6.1, §7. Bloqué par : une table des gains sur toutes les transitions créatrices de valeur, des tests du runtime sur
la réservation complète et sur la garantie retenue jusqu'au recouvrement, et des `p` et `q` mesurés. Suivi : #4015.

**E.63 — Dimensionnement de l'exposition (D-0550) `[RATIFY]`.** Dimensionner le registre de D-0549 par quatre décisions : un
échantillonneur en ligne qui ne libère l'exposition que sur verdict, le taux de contrôle étant fixé par une règle à partir des
`q` et `d` mesurés ; le multiple de pénalité `m` ; la libération au verdict de la valeur réglée de force, avec la fenêtre de R12.1f
tirée de `max(W_resp(ε), floor)` ; et la question de savoir si la mise en jeu de base compte dans `L`. À `timeout`, appliquer le
`φ` de R12.1d au séquestre inutilisé quand le mineur a acquitté et est resté disponible, et ne rembourser en entier que s'il
n'a jamais acquitté. *Valeur provisoire :* la fenêtre de 7 j et le remboursement intégral à l'expiration. Rattachement : §12.1. Bloqué par :
des `q` et `d` mesurés et la latence de l'échantillonneur, les correctifs de #4388, une borne sur les republications à reçu égal, et un signal
d'acquittement et de vivacité du mineur. Analyse :
exposure-finality-horizons.md.

**E.31 — Répartition du règlement terminal en cas de perte de DA `[TBD]`.** Trancher : la règle de remboursement intégral de D-0430
reste-t-elle en vigueur, ou une règle justifiée séparément, « payer le dernier reçu cumulatif cosigné, rembourser la
queue invérifiable », la remplace-t-elle, y compris le prédicat de preuve et le sort du crédit de travail et des canaux
à terme. *Valeur provisoire :* remboursement intégral du séquestre en cas de DA terminale irrécupérable. Rattachement : §13.0, §13.2.
Bloqué par : #1948.

<small>Morceau 154 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.32 — Sémantique de remboursement de la mise en jeu parrainée `[PARTIAL]`.** D-0530 interdit la mise en jeu déléguée par des tiers
auprès des validateurs ou des mineurs (la mise en jeu d'un opérateur est uniquement une mise en jeu propre), ce qui ne laisse ici en question que la mise en jeu
parrainée institutionnelle ou de la Foundation (`SponsorPosition`). Ratifié pour le devnet et le testnet (R6.1a) : une
caution appartenant au parrain, de mise en jeu seule, qui compte comme mise en jeu propre sur les runtimes où
`sponsored_self_stake_enabled` est actif, remboursée uniquement au parrain après
la fenêtre de sortie de mise en jeu du rôle sur le préfixe finalisé, avec un acheminement des récompenses selon la politique de position enregistrée, et
une mise en jeu propre et une mise en jeu parrainée déclarées séparément. Restent ouverts pour le mainnet : la mise en jeu parrainée peut-elle jamais
satisfaire la mise en jeu propre, les plafonds par parrain et par opérateur, et la possibilité de recouvrer une confiscation quand le parrain détient son
principal gelé sous la retenue fongible d'un autre pallet (les retenues recouvrent les gels ; la même lacune vaut pour
les gels de mise en jeu propre et de délégateur). Une telle confiscation échoue de façon atomique, et l'appel qui en a besoin échoue
avec elle : le `finalize` d'un canal qui fait perdre la mise en jeu d'audit ne peut pas aboutir tant que la retenue n'est pas levée. La cascade des confiscations est fixée au §11.3. *Valeur provisoire :* le mainnet ne
compte pas la mise en jeu d'un parrain comme mise en jeu propre. Rattachement : §6.1, §11, §15, annexes C/D. Bloqué par : #683 (mainnet).

**E.33 — Classe de mineurs du niveau SOFT (sans TEE) `[TBD]`.** Définir de bout en bout le niveau d'assurance sans TEE : l'entrée
(rafale de calibration vérifiée + mise en jeu, sans preuve de TEE ni de SKU), le règlement (signatures de tour par la clé de session du mineur

- reçu de l'agent à la place des signatures d'enclave), la résolution des litiges (quorum de validateurs sur la réexécution de la voie
des contrôleurs, R3.5d, au lieu d'une preuve par signature d'enclave), le taux de contrôles inopinés, l'**exclusion** du plancher de demande par mineur (pas d'identité
matérielle ⇒ les paiements de plancher par mineur sont exploitables par attaque Sybil), et l'information des agents sur les prix. *Valeur provisoire :*
SOFT = plafond provisoire réduit + multiplicateur de pointe ≥ 1 +
`soft_tier_spot_check_rate_ppm` ; HARD =
`min(empirical, discounted SKU)` quand une preuve de TEE existe. **Ce point est la dépendance porteuse de la
reformulation ratifiée rendant le TEE facultatif (`D-0432`, §3.2 R3.2) : le niveau SOFT est admis à part entière, mais son
chemin de règlement et de litige n'est pas encore entièrement spécifié.** Rattachement : §3.2, §4, §7, §12, §13. Bloqué par : #650.

**E.34 — Classes de charge de travail des certificats de travail au-delà des LLM `[PARTIAL]`.** La mesure de `G_n` tenant compte de la classe
(LLM / diffusion / modèle du monde / politique de contrôle + plafonds de garde-fou ajustés par classe) est en place. Restent ouverts :
la couverture des certificats par classe et le choix de la vérification, en figeant `workload_class` dans le format de transmission du certificat
au-delà de la seule valeur LLM/GEMM de la v1. Le plancher de règlement premium ≥ 1,5× est en place depuis #535.
*Valeur provisoire :* les classes non LLM démarrent en TEE + rejeu d'audit échantillonné ; le *sum-check* GEMM est l'option premium
en ligne. Rattachement : §4, §7. Suivi : #1944 (y compris la liaison de la classe dans le format du certificat).

<small>Morceau 155 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.35 — Réajustement bidirectionnel de la mise en jeu des validateurs et κ agrégé `[TBD]`.** Définir le mécanisme de
*réduction* du plancher de mise en jeu (pas borné, fenêtre TWAP, hystérésis, plancher strict à la base CoCVoC,
annonce et grâce ≥ sortie de mise en jeu), et dire si κ_cc et la cible agrégée de mise en jeu rapportée à la valeur sécurisée (~20 %)
s'unifient en un seul κ ratifié. *Valeur provisoire :* pas de réajustement à la baisse ; plancher de base ratifié à 1 200 000 FLOP (D-0440 ; l'exigence
CoCVoC est ≈1 163 309 FLOP). Rattachement : §11. Bloqué par : #556.

**E.36 — Classes d'attesteurs de travail externe `[TBD]`.** Définir des ensembles d'attesteurs de qualité marché pour le travail
hors chaîne réglé par séquestre (curation de données, revue de PR, SLA d'API) : forme du registre, épinglage de la version de l'ensemble à la création
du séquestre, branches d'expiration obligatoires, étiquetage du niveau d'assurance (la qualité marché n'est jamais présentée comme une qualité protocole).
Rattachement : §13, annexe D. Bloqué par : #637.

**E.37 — Posture de confidentialité du transport attesté (CVE-2026-33697) `[TBD]`.** Les attaques par relais contre le TLS attesté
rompent la liaison preuve↔canal ; l'intégrité du règlement n'est pas touchée (l'argent ne bouge que contre les signatures
de la clé d'enclave engagée en chaîne), mais la confidentialité de session et le rendez-vous de `open_channel`
héritent de l'exposition. *Valeur provisoire :* aucune garantie de confidentialité de session au-delà du chiffrement de la mémoire par le TEE ;
le rendez-vous est traité comme un transport non fiable. Rattachement : §12, §13. Bloqué par : #1823.

**E.38 — Politique de conversion et de libération non résolue `[RATIFY]`.** Le §8.2 spécifie l'allocation de genèse
et le chemin d'airdrop décidés. *Valeur provisoire :* ratifier les plafonds du score de conversion et l'agrégation sous-linéaire,
l'identité comptable et les règles de dépense signée par le propriétaire, les portes de demande vérifiable et de durée maintenue,
la base d'activité de la cohorte des validateurs, et la possibilité de faire appel d'une activité sous-comptée. (D-0539
remplace l'ordre de libération des attributions Validator par le déblocage linéaire dès la genèse de R8.7.) Décider du
sort du principal Miner et Agent qui ne se débloque jamais. La question de savoir si un verdict de fraude confirmé après la
fenêtre de litige annule le crédit de déblocage ou de dépense suit E.44. Risque résiduel : une fois son quart liquide,
un mineur peut s'acheter de l'inférence à lui-même par un agent qu'il contrôle et débloquer le reste au prix de la jambe de frais
des validateurs de 15 % (dont 1 % finance le pool d'audit ; D-0525), soit environ 11,25 % du principal ; un agent peut
de même payer, sur son principal verrouillé, un mineur qu'il contrôle, en récupérer environ 85 % comme paiement de ce
mineur, et débloquer en plus un tiers de la dépense. Aucune règle de contrôle commun du runtime ne lie l'un ou l'autre (voir E.49). Selon
D-0531 (#1358), l'ancien modèle de commissions de parrainage en chaîne du classeur (6–10 %) est remplacé par un
classement public dans l'explorateur et des loteries de parrainage périodiques, financés par
`genesis_reserve` = 800 000 000 FLOP et réglés hors chaîne. Décider du
sort du reliquat non alloué, de la publication des entrées de filtrage détenues par l'opérateur, et du
contrôleur de libération de `genesis_reserve`. Rattachement : §8.2, §9.3. Bloqué par : #257,
#1175, #1354, #1357, #1358.

<small>Morceau 156 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.54 — Profil d'activation du stockage payant des agents `[RATIFY]`.** Fixer, pour le §5.4, les largeurs et l'ordre canoniques du format de transmission,
les domaines de message et les vecteurs inter-langages ; les suites de chiffrement, de découpage, de codage par effacement et d'enveloppement de clés ; les frontières de capacité,
de révocation, de clôture de voie et de récupération de clé ; la fenêtre de réclamation de voie épinglée au financement,
`lane_claim_window_blocks`, et son exposition budgétaire résiduelle après clôture ; les preuves de garde et d'audit à défis imprévisibles,
la sélection, la qualité pour agir et l'arbitrage objectif des fautes ; les fenêtres d'activation, de service, de contestation, de réparation et de rétention
terminale ; la réservation de garantie, l'encodage des budgets par emplacement et par tranche, le sort des confiscations et des indemnisations ; et
les limites de capacité, d'objets, de demandes et de crédit, avec une économie tarifaire étayée par des bancs d'essai. Le profil **DOIT**
séparer les obligations de chiffrement du client des prédicats d'enveloppe contrôlables par les validateurs, et épingler le droit à la mise en place
par écriture, le plancher des frais de mise en place (quand `F` = 0 est admissible compte tenu de la couverture du travail ponctuel
de R5.4e), l'encodage et les bornes des accumulateurs de position par emplacement et par tranche de R5.4f et des droits
historiques, les réservations fermes (*take-or-pay*), avec réutilisation de la capacité et
sémantique de transfert, la cardinalité des réservations par payeur (une réservation active, ou une par durée, et
la possibilité que des durées se chevauchent ; §1.1 face à F.7), des tarifs fixes de voie de service avec frais de demande payés d'avance, le
quorum de tête et la question de savoir si deux quorums de tête quelconques d'un même groupe de fournisseurs doivent partager un signataire (`2q > n`),
l'échéance du séquenceur et l'ordre de bascule, la cadence et la grâce des points de contrôle, l'inégalité du taux
d'audit `p_a × c_r ≥ c_s` et toute preuve ponctuelle de dérivation des fragments à l'activation d'un objet, la compensation
de la caution avec les gains retenus, et des recours distincts en cas de faute. La règle d'arrondi et de droit au
remplacement est fixée par R5.4e/f ; aucune valeur de tarif, de caution ou de taux d'audit n'est ratifiée ici. Il **DOIT**
épingler la comptabilité agrégée du travail tenté, du trafic et du crédit, les bornes de nouvelles tentatives, le comportement au redémarrage, la reconstitution
à temps monotone et les réserves protégées du protocole, y compris les chemins d'admission échouée et de réparation. *Valeur provisoire :* stockage payant désactivé (hors du périmètre de réseau de développement de R5.4q, D-0512) ; aucun tarif chiffré de lancement, aucune garantie
d'indemnisation, aucune prétention de disponibilité continue. Le profil d'activation **DOIT** énumérer, pour chaque nouvelle
limite du protocole, son nom, son unité, sa plage autorisée, son consommateur, sa mutabilité par la gouvernance et son comportement pour les contrats existants.
Le profil E.54 **DOIT** contraindre les délais qu'il permet pour l'activation, la contestation et les demandes financées, de sorte
que, pour toute frontière de clôture de voie `C`, la `lane_claim_window_blocks` `W` épinglée au financement couvre la
maturité maximale restante des droits à la mise en place et toute échéance de demande financée touchant les créances
de cette voie. Chacun de ces droits **DOIT** devenir encaissable, et chacune de ces échéances **DOIT** expirer, au plus
tard à `C + W`, en tenant compte des délais séquentiels et des règles de bornes incluses ou exclues. Un profil
ou une admission qui permet une obligation au-delà de cette échéance **DOIT** être rejeté ; des bornes manquantes
**NE DOIVENT PAS** être traitées comme nulles.
La qualification du profil et l'admission **DOIVENT** établir, sous le comportement de finalité permis par le protocole,
au moins une occasion réelle d'appel au runtime après l'accomplissement de tous les préalables du droit et
alors que la hauteur finalisée connue reste inférieure ou égale à l'échéance inchangée. Des bornes non prises en charge ou
manquantes **DOIVENT** faire rejeter la qualification ou l'admission, et le travail concerné **NE DOIT PAS** être activé avant
cette qualification, y compris sur les réseaux de développement. Cela établit la validité de l'encaissement, non
l'inclusion garantie de la transaction ; la seule arithmétique des temps de maturité **NE DOIT PAS** être invoquée pour exclure
un saut de finalité couvrant tout l'intervalle d'encaissement.
Les limites numériques ratifiées du protocole **DOIVENT** entrer ensemble dans le YAML canonique des paramètres, dans l'annexe A générée
et dans les contrôles de consommation par les appelants, avec leurs implémentations. Le profil **DOIT** fixer le
corps électoral du tarif d'époque (les validateurs qui déclarent de la capacité), les poids par mise en jeu, l'agrégation par la médiane et les égalités,
les votes manquants, la borne de pas par époque, tout plancher ou plafond de gouvernance, le garde-fou de marge de demande
et son nombre d'époques, la réponse à une suroffre durable, les frontières de mise à jour et les versions immuables, avec une analyse des votes stratégiques, des cartels et de la
sous-offre au regard des coûts mesurés des fournisseurs ; les prix qui engagent sont le tarif d'époque selon
R5.4e. Les versions de tarif acceptées
**DOIVENT** rester des entrées versionnées des réservations ; les coûts du matériel, les hypothèses de conversion du jeton et les estimations de demande
et de marge **DOIVENT** rester des entrées de l'opérateur ou du simulateur. Rattachement : §5.4, F.7, G.4. Décision : D-0506. Bloqué par : la ratification du profil,
les preuves économiques et adverses, les preuves de placement et de réparation de E.47, et un témoin d'implémentation de bout en bout.
Suivi : #1564, #1565, #1566, #1567, #1568, #1569 ; les preuves Lean, Quint et de simulation sont en place depuis
#2397, #2142 et #2152.

<small>Morceau 157 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**E.40 — Distribution des jambes des agents et de la mise en jeu `[TBD]`.** Spécifier comment les pools
`agent_share_ppt` (10 %) et `staker_share_ppt` (5 %)
sont versés : selon D-0530, la jambe `staker_share_ppt` de 5 % est allouée au
**pool communautaire de mise en jeu verrouillé dans la durée**, sur sept niveaux de durée de verrouillage, sans aucun risque de confiscation et
sans intermédiaire validateur ni mineur (les poids exacts des niveaux et la mécanique de distribution des réclamations restent E.40) ;
l'ensemble éligible de la jambe des agents et sa base de prorata (agents : dépense d'inférence vérifiée, non confirmé),
la cadence, le traitement de la poussière et, pour la jambe de la mise en jeu, la liquidité ou non des versements à l'émission (les versements de la jambe des agents sont
liquides selon R9.13). La jambe des agents doit aussi choisir son unité comptable (compte propriétaire, clé déléguée ou
identité d'agent enregistrée), dire si la dépense signée par le propriétaire hors des plafonds de délégation du §6.2 compte
(yellowpaper#31), et fixer sa base de dépense : valeur réservée réglée par séquestre, ou `Σ G_n` réglé au travail sur des
tours cosignés et porteurs de TOPLOC (yellowpaper#32). Une comptabilité par identité fait du nombre d'identités le levier
de récompense : les crédits par identité exigent donc un filtrage par la demande vérifiable. Tant que ce point n'est pas ratifié, les deux jambes s'accumulent dans
des comptes de pool souverains et ne sont jamais distribuées (§9.1 R9.12). *Valeur provisoire :* pool communautaire de mise en jeu
verrouillé dans la durée, sur 7 niveaux, pour la jambe de la mise en jeu ; l'unité comptable et la base de dépense des agents restent
non confirmées, les bases « réglée par séquestre » et « réglée au travail » restant toutes deux ouvertes. Rattachement : §9. Bloqué par : #1350, #1351.

<small>Morceau 158 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### Annexe F — Formats des messages et du stockage

Dispositions canoniques des champs, en transmission et en chaîne (normatif). Toutes les empreintes font 32 octets ; les préimages
à plusieurs champs concatènent (`‖`) les champs dans l'ordre indiqué. SCALE est le codec des charges utiles de stockage et d'extrinsèque
en chaîne, sauf mention contraire. Le corpus canonique positif et négatif est
`evidence/wire-format-v1.json`, validé par
`evidence/wire-format-v1.schema.json`. On le génère ou on le contrôle avec
`uv run --script evidence/generate-wire-format-vectors.py [--check]` ; les tests Rust, TypeScript et Python
consomment ce même fichier.

**Justification et sources.** Ce corpus ne contrôle que la conformité du format de transmission ; l'annexe F
n'établit pas la conformité du chemin de l'argent. Les transitions de montants ont un corpus
`money-path-v1` distinct et des notes de couverture. Les cas en place épinglent leur
commit du yellowpaper et leur identifiant de décision, et contrôlent les soldes, les événements et le stockage par l'exécuteur de pallets ;
les variantes de versement non résolues restent en attente auprès des responsables de leur décision.

#### F.0 Codec et profil de rejet

- Les entiers non signés fixes sont exactement `u8`/`u16`/`u32`/`u64`/`u128`, en petit-boutiste. Les encodeurs **DOIVENT**
rejeter les entrées négatives ou en dépassement ; ni saturation, ni troncature, ni conversion en virgule flottante, ni arrondi
ne sont permis. `H256`, AccountId32, les clés publiques et les signatures sont des chaînes brutes de 32/32/32/64 octets.

- Les champs d'une structure SCALE se concatènent dans l'ordre de déclaration. Les discriminants d'énumération font un octet et sont listés ci-dessous ;
`bool` vaut `00`/`01` ; `Option<T>` vaut `00` ou `01 ‖ T` ; `Vec<T>` est le SCALE canonique `Compact<u32>(count) ‖ items`. Les étiquettes inconnues, les booléens ou options invalides, les entiers compacts non minimaux, les champs tronqués, les violations
de bornes et les octets de fin à l'intérieur d'un objet délimité par sa longueur **DOIVENT** être rejetés.

- `Compact<u32>` utilise un octet en dessous de `2⁶`, deux en dessous de `2¹⁴`, quatre en dessous de `2³⁰`, et `03 ‖ u32LE` sinon.
Les longueurs sont des nombres d'éléments, jamais des nombres d'octets. Le corpus public comprend `0`, chaque frontière de mode,
`u32::MAX`, des encodages tronqués, des encodages trop longs et des valeurs plus larges que `u32`.

- Les empreintes portent sur les octets exacts indiqués, sans SCALE implicite, ni terminateur UTF-8, ni longueur, ni personnalisation
au-delà d'un domaine explicite. sr25519 utilise le contexte de signature `b"substrate"` de Substrate et signe les octets de message
indiqués ou l'empreinte de feuille de 32 octets. En dehors des messages de stockage de F.7, les messages signés sont
l'attestation de validateur, la feuille de transcription, le reçu d'agent v1 et l'acquittement d'agent par tour ; le message d'acquittement est
`channel_id ‖ turn_index:u32LE ‖ leaf_hash ‖ agent_send_ms:u64LE ‖ agent_recv_ms:u64LE`.

<small>Morceau 159 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### F.1 Préimages d'identité et de liaison

| Nom | Préimage / définition | Notes |
| --- | --- | --- |
| PendingCommitteeSeed | Option ; une clé absente se lit None. La première sortie VRF v donne Some(blake2_256(v)) ; toute sortie suivante donne Some(blake2_256(accumulator ‖ v)) | R15.4b ; octets bruts de l'empreinte, pas d'étiquette Option dans les préimages d'empreinte ; les créneaux ordinaires la laissent inchangée après la remise à zéro du premier bloc |
| Graine du comité Aleph v2 | blake2_256("flop/aleph-committee/v2" ‖ accumulator:[u8;32] ‖ SCALE(B:u32)) | R15.4b ; B est la frontière de comité |
| Graine du comité Aleph v1, repli | blake2_256("flop/aleph-committee/v1" ‖ Babe::randomness():[u8;32] ‖ SCALE(B:u32)) | R15.4b ; uniquement quand aucune sortie VRF n'a été capturée ; avertissement plus CommitteeSeedFallback à la rotation |
| task_hash v1 du rail direct | blake2_256("FLOP/POUI/TASK" ‖ 01 ‖ genesis_hash:H256 ‖ agent:AccountId32 ‖ nonce:u64LE ‖ model_hash ‖ payload_hash ‖ commit_hash) | identité de tâche dérivée par le producteur ; le runtime reçoit un H256 opaque et rejette la réutilisation dans sa table ProcessedTasks, locale au déploiement ; les validateurs DOIVENT exiger cette dérivation v1 avant de signer |
| channel_id v1 du canal de calcul | blake2_256("FLOP/COMPUTE_CHANNEL/ID" ‖ 01 ‖ genesis_hash:H256 ‖ agent:AccountId32 ‖ miner:AccountId32 ‖ nonce:u64LE) | dérivé par le runtime ; lie le protocole, le déploiement ou le réseau, les parties et le nonce de session |
| model_hash | content-v1 : la racine de contenu ci-dessous ; verity-v1 : racine de Merkle dm-verity de l'image empaquetée (blocs de 4 Ko) | engagement mesuré (§3.3 R3.2a) ; épinglé dans le registre par couple (modèle, précision) ; H256 opaque en chaîne |
| racine de contenu (content-v1) | SHA256(‖ sur les fichiers : u32BE(len(path)) ‖ path ‖ SHA256(file)), sur chaque fichier ordinaire, chemins POSIX relatifs en UTF-8 dans l'ordre des octets | content_root de modelpack |
| image empaquetée | les mêmes fichiers dans le même ordre, chacun complété par des zéros jusqu'à une frontière de 4 096 o | entrée dm-verity de verity-v1 ; le blob DA ModelWeightsRef |
| table des fichiers DA v1 | JSON UTF-8 {"format":"flop-model-files/v1","image":`<image DA commitment, 64 lowercase hex>`,"files":[{"path","size","sha256"}, …]} : clés dans cet ordre, sans espace, fichiers dans l'ordre de la racine de contenu, ≤ 16 Mio | sœur de l'image, de classe Leased (R3.2c) ; son empreinte donne la racine de contenu |
| output_hash | engagement sur la sortie de l'inférence | lié dans report_data + ValidatorAttestation |
| decode_policy_hash v1 | SHA256("FLOP_DECODE_POLICY_HASH_V1" ‖ SCALE(DecodePolicy)) | DecodePolicy = version:u16(1), class, tokenizer_hash, SamplingParams, stop_conditions_hash, output_transform, class_policy_hash ; étiquettes de classe TextGeneration=0, ImageDenoise=1, Rollout=2, ControlLoop=3, Other(u16)=4 ; étiquettes de transformation de sortie Identity=0, TransformId(H256)=1 |
| SamplingParams | temperature_milli:u32, top_p_ppm:u32, top_k:u32, repetition_penalty_ppm:u32, beam_width:u16, seed:u64 | SCALE à largeur fixe, dans cet ordre ; la politique en entiers évite les encodages en virgule flottante |

<small>Morceau 160 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Nom | Préimage / définition | Notes |
| --- | --- | --- |
| report_data v1 | SHA256(task_hash ‖ gn_weight:u64LE ‖ latency_ms:u64LE ‖ model_hash ‖ output_hash ‖ decode_policy_hash ‖ SCALE(tee_type)) ‖ 00×32 | exactement 64 o ; étiquettes de TEE IntelTdx=0, NvidiaHopperCc=1, NvidiaRubinCc=2, Simulator=3 |

Le runtime du rail direct ne peut pas reconstruire `task_hash`, parce que la charge utile, l'engagement, l'agent et le nonce ne sont pas
tous des arguments de l'appel. Le contrôle qu'il déploie commence à l'égalité exacte avec le H256 en attente et au rejet local
du rejeu. C'est une frontière de confiance explicite, non un repli implicite : la protection entre déploiements dépend de ce que
les validateurs actifs imposent la dérivation v1 côté producteur avant d'attester.

#### F.2 Attestation et preuve (rail direct, §3.6)

| Structure | Champs | Contrainte |
| --- | --- | --- |
| ValidatorAttestation v1 | dans l'ordre task_hash:H256, gn_weight:u64, latency_ms:u64, model_hash:H256, output_hash:H256, decode_policy_hash:H256, tee_type, quote_verified:bool, event_log_verified:bool, hardware_id_hash:H256, validator_id:[u8;32], signature:[u8;64] | taille SCALE à champs fixes de 275 o ; la signature couvre les dix premiers champs (179 o), hors validator_id et signature ; le signataire DOIT être actif, les n-uplets à signer DOIVENT concorder octet pour octet, les identifiants des signataires DOIVENT être distincts, et le lot DOIT atteindre le quorum |
| quorum d'attestation | ceil(active_count × validator_attestation_threshold).max(1) signataires distincts | 2/3 par défaut, gouvernable par root |
| PendingVerifications / PendingProof | enregistrement de preuve indexé par task_hash | protégé contre le rejeu par ProcessedTasks[task_hash] |
| StarkProof (soumission) | ≤ ~2 Mo de données d'appel | transitoire ; élagué avec le bloc ; pas un stockage en chaîne |
| Racine agrégée | racine de Merkle par domaine sur les empreintes keccak256 d'énoncés vérifiées | envoi inter-chaînes |

<small>Morceau 161 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### F.3 Transcription de session (canal de calcul, §12.1)

| Structure | Champs | Contrainte |
| --- | --- | --- |
| SettlementClass | Standard=0, CertificatePremium=1 | choisie et fixée par open_channel ; force_open implique Standard ; CertificatePremium active le règlement adossé à un certificat ; les étiquettes inconnues sont rejetées selon F.0 |
| SessionEvidenceSlot | Activation(u32)=0, Transcript=1 | allocation DA immuable par canal ; index d'activation inférieur au max_turns du SLA ; les étiquettes inconnues sont rejetées |
| TranscriptLeafVersion | V0=0, V1=1, V2=2, V3=3 | énumération SCALE obligatoire en tête de tout conteneur de tour actuel de règlement ou de litige ; les étiquettes inconnues sont rejetées ; le vérificateur choisit exactement une préimage et ne réessaie jamais |
| VerifiedTurn | dans l'ordre : leaf_version, turn_index:u32, h_in:H256, h_out:H256, g_n:u128, decode_policy_hash:H256, h_ids:H256, toploc_commitment_hash:H256, miner_recv_ms:u64, miner_done_ms:u64, latency_ms:u64, enclave_sig:[u8;64], merkle_path:Vec | taille SCALE de 269 + compact_len(L) + 33L o pour un chemin de longueur L |
| h_ids v1 | prompt_ids:u32[], generated_ids:u32[] | blake2_256(prompt_count:u32LE ‖ prompt_ids:u32LE… ‖ generated_count:u32LE ‖ generated_ids:u32LE…) ; les deux décomptes sont des u32LE de largeur fixe, non des SCALE Compact ; chaque identifiant de jeton est un u32LE |
| Feuille V3 | blake2_256(channel_id ‖ turn_index:u32LE ‖ h_in ‖ h_out ‖ g_n:u128LE ‖ decode_policy_hash ‖ h_ids ‖ toploc_commitment_hash ‖ miner_recv_ms:u64LE ‖ miner_done_ms:u64LE ‖ latency_ms:u64LE) | préimage de 236 o ; la signature porte sur l'empreinte de feuille de 32 o ; h_ids DOIT être non nul en FCC4 |
| Feuille V2 | V3 sans h_ids ni toploc_commitment_hash | préimage de 172 o ; lie la politique de décodage mais ne prétend pas à la liaison V3 des identifiants de jetons et de TOPLOC (#1404) |
| Feuille V1 | V2 sans decode_policy_hash | préimage de 140 o ; format hérité, uniquement là où le canal n'a pas de marqueur ChannelDecodePolicies (#686) |
| Feuille V0 | V1 sans les trois champs de temps | préimage de 116 o ; format hérité, uniquement là où le canal n'a pas de marqueur ChannelDecodePolicies |
| Chemin de Merkle | chaque élément (sibling_hash:H256, sibling_is_left:bool) ; nœud = blake2_256(left ‖ right) | l'ordre des feuilles est l'ordre des tours ; la gauche vient en premier ; un dernier nœud impair est dupliqué ; la racine vide est 00×32 ; la racine d'une feuille unique est la feuille ; le nœud n'a pas de préfixe, parce que sa préimage de 64 o se distingue par sa longueur de toute préimage de feuille |
| acquittement de l'agent par tour | sr25519 sous la clé d'agent du canal, sur channel_id ‖ turn_index:u32LE ‖ leaf_hash ‖ agent_send_ms:u64LE ‖ agent_recv_ms:u64LE | contresigne l'empreinte de feuille et les deux entrées de temps ; distinct du reçu de l'agent v1 ; implémenté par turn_ack_message dans sdk/typescript/src/compute-channel/transcript.ts et sdk/rust-compute-channel/src/transcript.rs |

<small>Morceau 162 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Structure | Champs | Contrainte |
| --- | --- | --- |
| reçu de l'agent v1 | sr25519 sur "FLOP/COMPUTE_CHANNEL/RECEIPT" ‖ 01 ‖ channel_id ‖ final_root ‖ aggregate_gn:u128LE ‖ payable:u128LE | autorise exactement le canal, la racine, l'agrégat et le montant du règlement ; payable est un décompte u128LE d'unités de base de 10⁻¹⁸ FLOP ; c'est le montant brut du règlement lié au reçu, dérivé comme la totalité du séquestre réservé pour un settle coopératif, comme le tarif P de R12.1d pour force_settle, ou comme la valeur de remplacement contract_payment stockée pour un canal à terme (R12.1i) ; au règlement, payable est réparti à 85 % pour le mineur (inference_fee_miner_share_ppt) et à 15 % pour les validateurs (inference_fee_validator_share_ppt), part sur laquelle est financée l'affectation de 1 % à l'audit (audit_fee_split_ppm) (D-0525), et un canal à terme rembourse en outre à l'acheteur la disponibilité non acquise ; D-0545 épingle les conditions prospectives du profil 1, tandis que les canaux anciens conservent le comportement de paiement historique |
| offre permanente au comptant v4 | sr25519 sur "flop-session-offer-v4" ‖ genesis:SCALE ‖ fee_profile:u8 ‖ spot_payload | l'appel 52 n'accepte que le profil 1 ; les conditions à terme sont rejetées ; l'ancien appel 25 et les octets v1/v3 restent inchangés |
| acceptation d'offre au comptant v4 | sr25519 sous la clé d'agent, sur "flop-session-offer-accept-v4" ‖ genesis:SCALE ‖ agent:SCALE ‖ fee_profile:u8 ‖ spot_payload ‖ measured_root ‖ decode_policy_hash ‖ agent_key ‖ escrow:SCALE ‖ settlement_class:SCALE | le marqueur de suppression partagé du nonce du mineur empêche le rejeu d'une version à l'autre ; les deux signatures lient le même profil |
| contrôle de aggregate_gn | somme contrôlée des VerifiedTurn.g_n distincts soumis, après vérification des signatures et des chemins (verified_work_from_turns) | DOIT être égale à aggregate_gn ; arithmétique et authentification uniquement (§11.2 R11.2a) |
| bornes du lot | ≤ channel_max_settlement_turns tours ; chemin ≤ channel_max_merkle_path_len | — |
| ChallengeWindowExtensions | channel_id:H256 → extensions:u8 | nombre, par canal, de prolongations d'échéance pour DA dégradée, au plus 1 (R13.0b) ; l'unique prolongation ajoute channel_dispute_response_window_blocks à l'échéance en cours de contestation ou de réponse, et elle est effacée à la clôture du canal |

Pour la v4, `spot_payload` est la concaténation des champs SCALE de l'offre au comptant existante :
`miner`, `model_hash`, `precision`, `enclave_key`, `min_escrow`, `sla`, `capacity_hint`,
`expiry`, `nonce`, dans cet ordre. Il exclut l'étiquette d'option `forward: None`.
Le jeu d'essai partagé entre le pallet, Rust et TypeScript est `test-vectors/compute-channel/profiled-offer-v4.json`.

`SettlementClass` choisit la sémantique de règlement ; ce n'est pas le niveau d'assurance HARD/SOFT. Ce dernier est
un instantané distinct de la calibration du mineur, pris lors d'un `open_channel` coopératif ou d'un `force_ack`
sans permission. L'argument `enclave_key` fourni sur l'un ou l'autre chemin est une clé de signature de session ; le pallet
ne vérifie pas la provenance TEE de cette clé et ne la sous-entend pas.

<small>Morceau 163 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**R12.1i — `payable` du reçu.** La vérification **DOIT** dériver le `payable` du reçu de l'agent v1 de
l'état du canal et du chemin de règlement, comme le définit la ligne ci-dessus.

**Seuil des versions acceptées.** Un `ChannelDecodePolicies[channel_id]` présent n'accepte que des feuilles V2/V3
explicitement étiquetées et exige une empreinte de politique égale ; un marqueur absent (canal ouvert avant la liaison à la politique)
accepte les V0–V3 explicites. `ChannelWireProfiles[channel_id]=1` exige le reçu v1 ; un marqueur absent n'accepte
que la préimage de reçu historique de 96 o, sans étiquette, et une valeur inconnue est refusée à échec fermé. Les nouvelles ouvertures écrivent les
marqueurs de politique de décodage et de profil de transmission. Les enregistrements
et les montants des canaux existants ne sont pas réécrits. V2 reste un format de preuve explicitement inférieur et **NE DOIT PAS** être
présenté comme une assurance liée à V3/TOPLOC. Les hôtes du SDK refusent une feuille V2 porteuse de TOPLOC (#1404) ; supprimer
l'acceptation qui subsiste dans le runtime ou ajouter une liaison relève de la décision #1594.

**R12.1j — Politique de décodage par canal.** À l'ouverture, `ChannelDecodePolicies[channel_id]` épingle un seul
`decode_policy_hash`. Cette empreinte **DOIT** être identique pour tous les tours V2/V3 du `channel_id` et
**NE DOIT PAS** varier d'un tour à l'autre, quel que soit le nombre d'agents qui participent au pipeline.

**Conteneur de transcription DA.** Les SDK actuels émettent `FCC4 ‖ channel_id:H256 ‖ turn_count:u32LE`, suivi de chaque
tour sous la forme `leaf_version:u8 ‖ turn_index:u32LE ‖ h_in ‖ h_out ‖ g_n:u128LE ‖ has_policy:u8 [‖ policy_hash] ‖ h_ids:H256 ‖ toploc_hash:H256 ‖ recv:u64LE ‖ done:u64LE ‖ latency:u64LE ‖ enclave_sig:[u8;64] ‖ has_ack:u8 [‖ send:u64LE ‖ receive:u64LE ‖ agent_sig:[u8;64]]`, où `agent_sig` signe `channel_id ‖ turn_index:u32LE ‖ leaf_hash ‖ send:u64LE ‖ receive:u64LE` sous la clé d'agent du canal. `has_*` vaut
exactement 0/1. La cohérence entre version et champs de FCC4
est à échec fermé (*fail-closed*) : V0/V1 n'ont pas de politique et ont des champs V3 nuls ; V2 a une politique et des champs V3 nuls ; V3 a une politique
et un `h_ids` non nul. Les décodeurs consomment exactement les tours déclarés et rejettent les octets en trop ou tronqués. Rust/TS
peuvent lire les blobs historiques sans préfixe/FCC2/FCC3, uniquement pour les migrer vers une version de feuille explicite en mémoire ;
ils ne tirent jamais un choix de version en chaîne du succès d'une signature.

<small>Morceau 164 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### F.4 Disponibilité des données (§5.3)

| Structure | Champs | Contrainte |
| --- | --- | --- |
| DataRef v1 | SCALE dans l'ordre : commitment:H256, provider_id:u8, retention_class | 34 o fixes ; étiquettes de rétention Ephemeral=0, Leased=1 ; un fournisseur inconnu échoue à la recherche dans le registre, et une rétention inconnue échoue au décodage SCALE |
| sous-ensemble de fournisseurs | hash(commitment) → sous-ensemble de validateurs | uniforme sur les sièges actifs (D-0539), déterministe |
| codage par effacement | Reed–Solomon de rendement ½ : da_shard_count R=6, da_min_replication_factor k=3 | k quelconques sur R reconstruisent |
| classe de rétention | Ephemeral (≥ fenêtre de contestation) · Leased (durée fixe + dépôt remboursable) | §5.3 R5.3d |
| défi d'audit | blake2(audit_id ‖ shard) à réponse connue | lie à la possession (« servir ou être confisqué ») |

#### F.5 Constantes de bande TOPLOC (§3.4)

Constantes fixées par la gouvernance, par couple `(model, precision)`, consommées par `band_verdict` / `report_toploc_mismatch` :
`kappa_profile_hash`, `band_tau_accept`, `band_tau_slash` (voir
`toploc_band_tau_accept_bf16_milli`,
`toploc_band_tau_slash_bf16_milli`). Politique à deux seuils :
accepter / escalader / confisquer ; une cellule est inerte pour l'arbitrage (engagement requis) tant que sa porte de
matériel hétérogène n'est pas franchie.

#### F.6 Trace d'acceptation et de règlement

| Famille de vecteurs | Chemin consommateur accepté | Chemin négatif / de rejet |
| --- | --- | --- |
| direct_rail_v1 | submit_validator_attestations → check_one → check_threshold → process_verified_poui_result | énumération ou booléen inconnu, mauvaise signature, signataire inactif ou en double, discordance de tuple, aucune tâche en attente, rejeu ou quorum insuffisant |
| compute_channel_v1.channel_id/receipt | open_channel/force_open → channel_id ; settle/force_settle → verify_receipt | genèse ou réseau, partie, nonce, session, version de reçu, racine, agrégat, paiement ou signature incorrects |
| compute_channel_v1.leaf_versions/merkle | settle/force_settle → verified_work_from_turns → verify_turn_proof ; respond_dispute | version héritée non prise en charge, discordance de politique, tour en double ou hors plage, mauvaise signature, chemin, orientation ou racine incorrects, chemin trop long, ou dépassement de la somme contrôlée |
| compute_channel_v1.fcc4_transcript_blob | constructeurs de récupération DA, d'audit et de preuves des SDK Rust/TS/Python ; record_ack du mineur | version de conteneur ou de feuille inconnue, champs facultatifs incohérents, option invalide, troncature, octets en trop, ou acquittement d'agent qui échoue à verify_turn_ack |
| data_ref_v1 | da_registry::register_blob/pin/is_live et règlement du canal de calcul | énumération ou fournisseur inconnu, blob manquant ou expiré, engagement ou rétention incorrects, ou échec d'épinglage |
| Champs TOPLOC de V3 | submit_toploc_evidence/report_toploc_mismatch, plus les portes de présence et d'escalade du règlement | engagement nul ou manquant, liaison incorrecte au canal, au modèle, à la politique ou à la session, cellule non calibrée, escalade ouverte, ou verdict de discordance |

<small>Morceau 165 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### F.7 Stockage payant d'objets (§5.4)

**R5.4o — Encodage des enregistrements.** Chaque enregistrement **DOIT** porter une version de profil explicite et rejeter les variantes inconnues. Les signatures **DOIVENT**
lier l'empreinte de genèse de la chaîne et des domaines distincts par type de message. Toutes les listes et chaînes **DOIVENT** être bornées.
Les champs logiques ci-dessous **DOIVENT** être présents ; les largeurs canoniques, l'ordre des champs, les suites de codec et de chiffrement,
les octets de domaine et les vecteurs inter-langages **DOIVENT** être fixés par E.54 avant l'activation.

<small>Morceau 166 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Enregistrement | Champs logiques requis | Contrainte d'acceptation |
| --- | --- | --- |
| EpochTariff (en chaîne) | époque, numérateur / dénominateur du loyer par octet-bloc encodé, frais de mise en place par écriture et par fournisseur, numérateur / dénominateur de la récupération par octet, frais de demande, tarif précédent, borne de pas appliquée, version du plancher / plafond de gouvernance, nombre de déclarants et capacité déclarée / libre, compteur du garde-fou | médiane, pondérée par la mise en jeu, des votes des déclarants ; dans la borne de pas ; immuable une fois l'époque commencée |
| CapacityDeclaration (en chaîne) | fournisseur, époque, octets encodés offerts, octets encodés assignés, garantie réservée, vote | consentement à l'assignation ; capacité et garantie non réutilisées entre obligations simultanées ; vote compté seulement avec une déclaration |
| CapacityReservation (en chaîne) | identifiant de réservation, payeur, octets encodés réservés par emplacement, historique / génération des assignations avec le titulaire de l'emplacement et les bornes de position dans la durée, activation / fin, séquestre, tranches de financement par emplacement (début, longueur, tarif épinglé, budget plafond), positions d'intervalle créditées et droits historiques des fournisseurs, nombre d'espaces de noms, historique des transferts, cause de résiliation, réservations de garantie et loyer retenu, état, échéance de réclamation | conservation par emplacement et par tranche ; deltas de position de R5.4f ; les deltas échoués ou perdus sont remboursés au payeur ; ferme (*take-or-pay*) ; une par payeur et par durée ; priorité des réclamations pour faute ; pas d'assignations facturables qui se chevauchent |
| ServiceLane (en chaîne) | payeur, fournisseur, réservation, nonce de voie, version du tarif, budget fixe, séquence / écritures / octets / demandes / montant encaissés, époque de politique, fenêtre de réclamation épinglée en blocs, borne de clôture, échéance de réclamation, état | les budgets de voie partitionnent les fonds retenus ; un seul tarif par jeu de compteurs cumulatifs ; partagée par tous les espaces de noms et tous les délégués ; borne de clôture fixe et échéance sur préfixe finalisé ; pas de remboursement avant l'expiration des réclamations valides ; identifiants jamais réutilisés ; la réassignation du fournisseur préserve les réclamations |
| ProviderCheckpoint (en chaîne) | fournisseur, époque, racine sur (espace de noms → racine du manifeste, racine des têtes, séquence), engagement sur les compteurs cumulatifs, signature | un par fournisseur et par époque ; son absence après le délai de grâce, ou sa contradiction avec un reçu, est une faute ; preuves d'inclusion vérifiables par les clients |
| NamespaceManifest (hors chaîne, groupe de fournisseurs) | identifiant de réservation, espace de noms, séquence, objets, têtes, marqueurs de suppression, octets encodés vivants, génération du séquenceur, reçus de quorum | séquencé par le séquenceur selon l'ordre des générations ; chaque entrée assortie de reçus de quorum ; racine engagée dans le point de contrôle de chaque fournisseur |

<small>Morceau 167 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Enregistrement | Champs logiques requis | Contrainte d'acceptation |
| --- | --- | --- |
| PaidObject (entrée de manifeste) | espace de noms, identifiant d'objet opaque, version, propriétaire, engagement / longueur de la charge utile, profil déclaré de chiffrement / d'enveloppe de segments, profil de codec, racine des engagements de fragments, engagement sur le manifeste privé, reçus de garde, indicateurs de mise en place payée, état | charge utile opaque immuable ; enveloppe bornée ; tient dans les octets libres de la réservation ; les clients gardent hors chaîne les noms en clair, les contenus et les clés ; l'admission ne prouve ni le chiffrement ni le secret |
| MemoryHead (entrée de manifeste ; en chaîne seulement si épinglée) | espace de noms, clé opaque, identifiant / version d'objet, version précédente, séquence, époque de politique, marqueur de suppression | comparaison-échange autorisée ; une tête épinglée en chaîne fait autorité pour sa clé ; métadonnées bornées |
| HeadReceipt (hors chaîne) | espace de noms, clé, version précédente, nouvelle version, objet, séquence, séquenceur, signatures des fournisseurs | quorum de tête de E.54 ; des reçus contradictoires d'un même fournisseur sont une faute d'équivoque |
| ObjectCapability | émetteur, sujet, portée espace de noms / objet, opérations, limites d'octets / de demandes / de dépense, expiration, époque de politique, parent de délégation, signature | possession de la clé de demande ; atténuation ; révocation finalisée et limites du portefeuille |
| ServiceVoucher (hors chaîne) | voie, séquence, objet / version, engagement sur le nonce / la plage de la demande, écritures activées cumulées, octets dédoublonnés par demande, demandes et montant, signature du payeur ou du délégué autorisé | delta cumulatif uniquement ; le nombre de demandes et les frais avancent avant le premier segment ; aucune réutilisation d'une voie, d'un fournisseur, d'un objet ou d'une chaîne à l'autre |
| enregistrement d'admission de service (hors chaîne) | provision fournisseur / payeur / parent, identifiant d'opération / de tâche / de demande, octets et travail réservés / consommés, exposition impayée, compteurs de nouvelles tentatives, horloge de reconstitution, échéance | limites agrégées atomiques ; durable, ou à échec fermé ; n'est pas un bon de débit |
| preuve de garde / de service | réservation, objet, génération d'assignation, fournisseur, position / engagement de fragment, identifiant de défi, intervalle, ouverture / preuve, preuve d'inclusion au point de contrôle, signataire | preuve objective de E.54 ; un écho d'empreinte ou un journal du fournisseur ne suffit pas |

<small>Morceau 168 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### F.8 Service FCU et créances SLA

| Enregistrement | Représentation ordonnée | Identité et durée de vie |
| --- | --- | --- |
| FcuServiceProfile | version:u8; model_hash, measured_root, decode_policy_hash, meter_profile_hash, chunk_policy_hash, timing_policy_hash, remedy_policy_hash:H256; precision:u8; min_chunk_gn, max_chunk_gn, max_context_tokens, max_output_tokens:u128; max_concurrency:u32; acceptance_budget_ms:u64 | transport SCALE ; l'identité immuable est le Blake2-256 du tuple JSON UTF-8 `["flop-fcu-profile-v1",1,<seven lowercase fixed-width 0x hashes>,precision,<four unsigned decimal strings>,max_concurrency,<acceptance decimal string>,"1000"]` |
| FcuProfileQualification | evidence_hash:H256; witness_keys:[[u8;32];2]; max_delivered_entries:u64; pilot_qualified:bool; economics_qualified:bool | révision immuable indexée par (profile_hash,evidence_hash) ; deux clés de témoin distinctes et non nulles ; borne positive d'historique conservé ; les réservations vendues conservent leur révision |
| FcuProfileStatus | énumération SCALE Admitted=0, Retired=1, EmergencyPaused=2 | le retrait conserve l'éligibilité à l'exécution de ce qui a été vendu ; la pause d'urgence refuse toute nouvelle autorité d'exécution sans supprimer les créances monétaires |
| Horodatage UTC d'inclusion | (inclusion_block,utc_ms:u64) | écrit par l'inhérent Timestamp validé de ce bloc ; l'horodatage d'un bloc antérieur ne peut pas fournir l'heure d'achat courante ; l'autorité de service authentifie le bloc qui le contient par la finalité BFT vérifiée du nœud |

**R12.5p — Enregistrement exécutable de FCU.** Un enregistrement exécutable de FCU **DOIT** lier la genèse de la chaîne, l'identifiant de réservation,
l'empreinte du profil, les Q/P/R d'origine, le bloc d'achat finalisé et son horodatage UTC, le début et la fin en UTC
absolu, la frontière d'entrée et de livraison, et les deux opérateurs témoins. Une créance
de livraison **DOIT** lier l'identifiant d'exécution, l'empreinte de la demande acceptée, l'empreinte de la sortie, la racine des reçus,
le g vérifié et l'instantané immuable du bénéficiaire et du tirage. L'état **DOIT** distinguer
les créances provisoires, contestées, apurées et définitives ; un changement de cause **NE DOIT PAS** créer
un second passif d'exécution. F/C, les crédits payés et le grèvement de la réserve **DOIVENT**
survivre aux changements de propriété financière. Les domaines d'encodage **DOIVENT** être versionnés et
liés à la chaîne ; une autorité manquante **DOIT** entraîner le rejet, jamais fournir une qualification par défaut.

<small>Morceau 169 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

### Annexe G — Index des extrinsèques

Les extrinsèques critiques pour le consensus, sur lesquelles s'appuie quiconque écrit une implémentation (signatures normatives ; erreurs et événements
abrégés). La carte complète des opérations en chaîne est On-Chain Flows.

#### G.1 Canal de calcul — `pallet_compute_channel` (seule voie d'envoi de l'inférence, §12.1)

<small>Morceau 170 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Extrinsèque | Origine | Effet | Erreurs principales |
| --- | --- | --- | --- |
| open_channel(miner, model_hash, measured_root, decode_policy_hash, precision, enclave_key, agent_key, sla, escrow, nonce, settlement_class) | agent (signé) | réserve le séquestre ; fixe la SettlementClass de l'annexe F.3 ; réserve le débit par canal du mineur (R7.1e) et l'épingle avec le niveau d'assurance ; vérifie la racine mesurée par rapport au registre ; borne la fenêtre et le plancher de séquestre de cette ouverture non signée par le mineur (R7.1f) ; état → Open | discordance de racine ; plafond de réservation dépassé ; bail expiré ; MinerCapacityFullyReserved ; TooManyCapacityReservations ; UnconsentedSessionTooLong ; EscrowBelowCapacityFloor |
| force_open(miner, model_hash, measured_root, decode_policy_hash, precision, agent_key, sla, escrow, nonce) | agent (signé) | fixe SettlementClass::Standard ; état → PendingAck { ack_deadline } ; aucune clé de signature de session liée | plafond de réservation dépassé |
| force_ack(channel_id, enclave_key) | mineur désigné (signé) | lie la clé de signature de session, neutre quant à la provenance ; réserve le débit par canal (R7.1e) et l'épingle avec le niveau d'assurance ; état → Open | n'est pas le mineur désigné ; fenêtre écoulée ; MinerCapacityFullyReserved |
| set_capacity_reservation_rate(rate: Option) | mineur (signé) | fixe (ou remet à la totalité du plafond en vigueur) le débit en G_n/s que chaque canal ultérieur réserve (R7.1e) | ZeroCapacityReservationRate |
| drop_capacity_reservation(channel_id) | mineur désigné (signé) | canal Open uniquement ; libère sa réservation et met à zéro son débit épinglé, de sorte qu'il ne règle plus aucun travail | NotNamedMiner ; BadState |
| register_session_evidence(channel_id, slot, commitment, size_bytes:u32) | mineur désigné (signé) | canal Open financé uniquement ; alloue de la DA Ephemeral bornée selon R5.3g ; une nouvelle tentative identique préserve l'expiration ; n'émet SessionEvidenceRegistered que pour un nouvel emplacement | NotAParty ; BadState ; ZeroToplocCommitment ; VerifiedTurnOutOfBounds ; SessionEvidenceTooLarge ; SessionEvidenceConflict ; erreurs du registre |
| expire_force_open(channel_id) | quiconque (signé) | rembourse le séquestre en entier ; FailedAcks += 1 si séquestre ≥ plancher | encore dans la fenêtre d'acquittement |
| top_up_escrow(channel_id, amount) | agent (signé) | relève le plafond de capacité réservée (*splice-in*) | canal non Open |
| settle(channel_id, final_root, aggregate_gn, claimed_measured_root, agent_receipt_sig, transcript_ref, verified_turns) | mineur (signé) ; l'agent signe le reçu de façon bilatérale | vérifie le reçu versionné, la signature et le chemin de chaque tour explicitement versionné, les index distincts, l'agrégat contrôlé, la calibration / GnSink, la racine mesurée, l'enregistrement TOPLOC requis et l'absence d'escalade ouverte ; versement privé immédiat du séquestre réservé ; pas de crédit de travail public (R11.2b/E.44) | BadReceiptSignature ; UnsupportedLeafVersion ; AggregateGnMismatch ; TooManySettlementTurns ; MerklePathTooLong ; GnTripwireRejected ; erreurs de racine, de TOPLOC et d'escalade |

<small>Morceau 171 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Extrinsèque | Origine | Effet | Erreurs principales |
| --- | --- | --- | --- |
| force_settle(channel_id, final_root, aggregate_gn, claimed_measured_root, agent_receipt_sig, transcript_ref, verified_turns) | mineur ou agent (signé) | vérifie les mêmes portes de reçu, de tours et de réclamation ; calcule le tarif en deux parties P ; ouvre la fenêtre de contestation | erreurs de reçu, de tour, de racine et de réclamation ; rejette P > E avec TariffExceedsEscrow (R12.1d) |
| finalize(channel_id) | quiconque (signé) | après la fenêtre de contestation, verse P → mineur, (1−φ)(E−P) → agent, φ(E−P) → FLOPFoundationAccount (sans brûlage, R12.1d) ; P est exprimé dans l'unité de base du séquestre (10⁻¹⁸ FLOP), avec channel_base_per_turn = 1 unité de base et rate_G le prix par G_n épinglé du canal (R12.1d) | fenêtre non écoulée ; litige ouvert |
| timeout(channel_id) | quiconque (signé) | non-livraison → remboursement intégral (φ=0) | max_duration non dépassée |
| open_dispute(channel_id, contested_turn) | agent de la session ou validateur actif | verrouille channel_challenger_bond ; conteste un tour réglé, auquel le mineur répond par respond_dispute | NoDisputeStanding ; DisputeTurnNotSettled ; DisputeExists ; fenêtre écoulée ; transcription indisponible |
| open_bisection_dispute(channel_id, n_turns) | agent de la session ou validateur actif | verrouille la caution du contestataire ; n_turns est égal au nombre de feuilles réglées, une puissance de deux (de 2 à MaxSettlementTurns) ; lance des tours de point médian sur l'ensemble du lot | BisectionBadTurnCount ; DisputeTurnNotSettled ; erreurs de qualité pour agir et de fenêtre comme pour open_dispute |
| respond_bisection(channel_id, left_root, right_root) | mineur désigné (signé) | ouvre les deux racines filles, dont l'empreinte est égale à la racine parente de l'intervalle ; réinitialise la fenêtre de réponse | NotAParty ; BisectionNotAwaitingResponse ; BisectionBadChildRoots ; fenêtre écoulée |
| challenge_bisection(channel_id, choose_left) | le contestataire du litige | choisit la moitié gauche ou droite ; quand il ne reste qu'un tour, le mineur répond par respond_dispute | NotAParty ; BisectionNotAwaitingChallenge ; BisectionRoundCap ; fenêtre écoulée |
| respond_dispute(channel_id, leaf_version, turn_index, h_in, h_out, g_n, decode_policy_hash, h_ids, toploc_commitment_hash, miner_recv_ms, miner_done_ms, latency_ms, enclave_sig, merkle_path) | mineur (signé) | choisit exactement une préimage de feuille de l'annexe F ; vérifie la signature + l'appartenance Merkle | version non prise en charge ; mauvaise signature ou mauvais chemin ; fenêtre écoulée → fraude par défaut |
| report_toploc_mismatch(channel_id, evidence) | validateur actif | discordance d'activations jugée par le quorum → confiscation pour falsification | cellule non calibrée (inerte, à échec fermé) |

<small>Morceau 172 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### G.2 Rail direct PoI — `pallet_flop_poui` (synthétique / fantôme / calibration / simulateur, §3.6)

| Extrinsèque | Origine | Effet |
| --- | --- | --- |
| submit_stark_batch(proofs, gn_weight, task_hash, latency_ms, model_hash, output_hash) | mineur (signé) | enregistre dans PendingVerifications ; garde contre le rejeu ProcessedTasks[task_hash] |
| submit_validator_attestations(bundle) | aucune (inhérent non signé ; ensure_none) — l'identité des validateurs est authentifiée par les signatures contenues dans le lot, non par l'origine de l'extrinsèque | vérifie les signatures + contrôle de validateur actif + concordance des tuples + quorum ; au quorum, vérifie report_data/output_hash, crédite gn_weight, déclenche OnProofVerified |
| set_validator_attestation_threshold(perbill) | root / gouvernance | fixe la fraction de quorum BFT |

#### G.3 Mise en jeu, calibration, acquisition progressive, DA, HTLC

<small>Morceau 173 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Extrinsèque | Pallet | Effet |
| --- | --- | --- |
| register_miner(commission) / unbond (commission, delegate et set_commission dépréciés, D-0530) | miner_staking | caution de mise en jeu propre ≥ exigence proportionnelle à la capacité (§6.1) ; sortie de mise en jeu verrouillée contre la confiscation |
| register / rotate / un_jail / rejoin / do_slash | validators | register gèle effective_minimum_stake() et met en file dans ValidatorQueue ; rotate promeut de ValidatorQueue vers ActiveValidators, et exclut / dégèle ; un_jail (après MinJailBlocks = 3 600 pour une mise à l'écart pour défaut de disponibilité) et rejoin (pour les exclusions pour indisponibilité prolongée, en complétant la mise en jeu propre jusqu'à effective_minimum_stake()) rétablissent directement dans ActiveValidators tant que l'on est sous ActiveSetCap = 1 000 ; autorité de confiscation unique |
| sponsor_register_miner(miner, amount, commission, reward_policy) / sponsor_top_up(position_id, amount) | miner_staking ; parrain (signé) | R6.1a ; rejeté sauf si sponsored_self_stake_enabled (SponsoredSelfStakeDisabled). Enregistrement : les contrôles d'admission de register_miner, amount ≥ required_self_stake_for(miner), un adossement du parrain au-delà de ses gels de mise en jeu existants, et de la place dans l'index ; enregistre une mise en jeu propre de 0, plus une position de parrain Active gelée chez le parrain ; émet MinerRegistered{self_stake: 0} puis SponsorPositionCreated. Le complément accroît la position Active de l'appelant (SponsorPositionToppedUp). Libération : sponsor_unbond → sponsor_withdraw ; deregister_miner fait sortir de la mise en jeu toutes les positions Active, sauf si le mineur est occupé. Le compte du produit des confiscations est rejeté comme parrain ici et, sur les runtimes où la fonction est activée, dans sponsor_miner. Sur les runtimes où elle est activée, le parrain ne peut détenir aucun autre gel de mise en jeu dans l'un ou l'autre pallet de mise en jeu, ici comme dans sponsor_miner, et un compte parrain ne peut alors ni register_miner, ni top_up_self_stake, ni delegate (SponsorStakeOverlap). register_miner et cet appel attendent que les positions du compte issues d'un enregistrement antérieur soient retirées (StaleSponsorPositions) ; l'opérateur peut les retirer après le déblocage finalisé et faire sortir entièrement de la mise en jeu une position orpheline. Une quarantaine issue du balayage d'activation (LegacyOverlapCount) suspend tout crédit parrainé. Erreurs InsufficientSelfStake, InvalidSponsorAmount, TooManySponsorPositions, NotSponsor, InvalidSponsorPositionStatus, SponsorIsSlashProceedsAccount, SponsorStakeOverlap |
| sponsor_register_validator(validator, amount, reward_policy) / sponsor_top_up(position_id, amount) | validators ; parrain (signé) | R6.1a ; même porte. Enregistrement : les contrôles d'admission de register, amount ≥ effective_minimum_stake(), aucun parrainage actif restant d'un enregistrement antérieur (StaleSponsorPositions) ; mis en file comme pour register ; émet ValidatorRegistered{self_stake: 0} puis SponsorPositionCreated. Complément comme pour les mineurs. deregister fait sortir de la mise en jeu toutes les positions Active. Le compte du produit des confiscations est rejeté comme parrain ici et, sur les runtimes où la fonction est activée, dans sponsor_validator. La même règle du gel de mise en jeu unique s'applique, avec register, rejoin et delegate comme chemins de mise en jeu propre (SponsorStakeOverlap). Sur les runtimes où la fonction est activée, sponsor_unbond renvoie dans la file un validateur actif qu'il fait passer sous le minimum effectif (MinimumActiveValidators au plancher) |
| accept_benchmark_burst(...) / renew_benchmark_cap(...) | hw_calibration | plafond agrégé adossé à la mise en jeu / renouvellement du bail |

<small>Morceau 174 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Extrinsèque | Pallet | Effet |
| --- | --- | --- |
| claim_vested() | airdrop_vesting ; bénéficiaire (signé) | utilise la tête finalisée ; exige une attribution existante et un montant débloqué positif supérieur au montant réclamé ; réduit le gel de l'attribution et émet AirdropClaimed ; erreurs NoGrant, NothingToClaim |
| record_attested_gpu_inventory(...) / record_hardware_fingerprint(...) | hw_calibration | liaison à l'identité ; un changement invalide |
| batch_issue_calibration_jobs(...) | synthetic_tasks | paquet chronométré à usage unique, choisi par l'émetteur |
| create_grant(miner, amount) | work_vesting | Root uniquement ; exige la ligne de base de calibration §7 finalisée et non nulle du mineur, et en prend un instantané comme B_p (R8.1) |
| force_create_grant(miner, amount, pledge_baseline) | work_vesting | Root uniquement ; contourne explicitement le contrôle de la ligne de base de calibration finalisée, avec un B_p non nul fourni par l'appelant (R8.1) |
| register_miner(model_hash, gpu_model, vram_gb, tee_type) / set_measured_root | model_registry | disponibilité du modèle + racine mesurée (§3.3) |
| set_fcu_primary_admissions_paused(paused: bool) | compute_channel, Root ; appel additif 47 | ne met en pause que la nouvelle exposition primaire (R12.5h) ; la capacité de disponibilité native du candidat, fausse par défaut, rejette la levée de pause tant que l'intégration native n'est pas achevée, et protège aussi les appels primaires contre un bit de pause faux importé ; les lectures de configuration et les créances existantes restent indépendantes ; index et encodages existants inchangés |
| DA register / audit / top_up_lease / withdraw_lease(commitment) | da_registry | engagement DataRef ; audit « servir ou être confisqué » ; prolongation de bail gratuite ; withdraw_lease : éditeur (signé) ; exige un blob Leased existant, un éditeur concordant et pin_count == 0, sans condition sur lease_end ; retire le blob (plus aucun audit ne peut être émis) et rembourse l'intégralité du dépôt à l'éditeur ; n'annule pas un audit émis avant le retrait (E.47) ; erreurs UnknownBlob, NotLeased, NotPublisher, BlobPinned ; émet LeaseWithdrawn, LeaseDepositRefunded |
| create/redeem/refund_htlc, create_cross_chain_htlc, relay_preimage, register_relayer | has-station | cycle de vie des HTLC (§10) ; relayeur soumis à permission |
| délégation, plafonds et révocation session-key / agent-wallet | session_keys / agent_wallet | autonomie déléguée du §6.2 |

<small>Morceau 175 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### G.4 Stockage payant d'objets (§5.4)

**R5.4p — Épinglage des interfaces.** Ce sont des interfaces logiques ; E.54 **DOIT** épingler des types de fil bornés et des index d'appel avant
l'activation. Tout appel **DOIT** rejeter un profil inactif ou inconnu. Les événements **DOIVENT** comporter les identifiants de
réservation, de voie et d'objet concernés ainsi que les deltas comptables, sans contenus ni clés privés.

| Signature | Origine | Préconditions / erreurs principales | Événement |
| --- | --- | --- | --- |
| vote_tariff(epoch, tariff) | validateur éligible | époque suivante pas encore commencée ; compté seulement avec une déclaration de capacité ; doublon / inéligible | TariffVoteRecorded |
| declare_capacity(epoch, encoded_bytes) | validateur éligible | garantie disponible selon le profil de caution de E.54 ; non réutilisée entre obligations ; inéligible / garantie insuffisante | CapacityDeclared |
| open_reservation(reserved_bytes, term, max_cost, nonce) | payeur | capacités valides, fonds pour C_rent au tarif courant dans la limite de max_cost, capacité déclarée libre ; non autorisé / budget ou capacité insuffisants | ReservationPending ; ReservationActivated par assignation du protocole au prochain aléa finalisé, ou ReservationAborted avec restitution du séquestre |
| extend_reservation(reservation, additional_term, max_cost) | renouveleur autorisé et financé | consentement frais au tarif de l'époque de financement, capacité déclarée des fournisseurs ; clos / budget insuffisant | ReservationExtended |
| transfer_reservation(reservation, new_payer, consent) | propriétaire, avec l'acceptation signée du nouveau payeur | réservation active, aucun transfert en attente ; non autorisé / réclamations en attente | ReservationTransferred ; conditions, fournisseurs et passif inchangés |
| set_memory_head(namespace, key, expected_version, new_object) | propriétaire ou rédacteur à portée limitée | chemin lent facultatif, épinglé en chaîne ; version précédente exacte (épinglée en chaîne ou assortie de reçus de quorum) ; tête périmée / non autorisé | MemoryHeadPinned ; fait autorité pour cette clé sur les reçus des fournisseurs |
| post_checkpoint(epoch, root, counters_commitment) | validateur assigné | un par fournisseur et par époque, dans le délai de grâce ; doublon / tardif / contradictoire | CheckpointPosted ; tardif ou manquant après le délai de grâce, c'est une faute |
| (action du protocole, pas d'extrinsèque) libération du loyer par époque | exécution du bloc | état d'audit et de point de contrôle du titulaire historique de l'emplacement accepté pour l'intervalle ; fenêtre de contestation écoulée ; positions de durée non créditées ; uniquement R_sk(b) − R_sk(a) par emplacement et par tranche ; arithmétique contrôlée | RentReleased au titulaire de l'intervalle, y compris après un remplacement |
| challenge_storage(reservation, generation, evidence) | contestataire autorisé par le profil ; quiconque pour une équivoque | preuve objective : audit échoué, reçu de garde manquant après la fenêtre d'activation, point de contrôle manquant après le délai de grâce, ou reçus / points de contrôle contradictoires ; caution et qualité pour agir applicables ; assignation périmée / preuve invalide | StorageChallenged ; RepairAssigned / StorageFault / EquivocationSlashed liés au profil |

<small>Morceau 176 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Signature | Origine | Préconditions / erreurs principales | Événement |
| --- | --- | --- | --- |
| finalize_reservation(reservation) | tout appelant, pour une réservation expirée ou en échec | fin finalisée et liée à sa cause ; seulement après la clôture des réclamations et des passifs bornés ; règle les droits à loyer historiques qui subsistent ; aucune retenue vivante ; remboursement contrôlé par emplacement Σ_k B_sk − payé − retenu ; réclamations en attente | ReservationClosed, recours pour faute s'il y a lieu, loyer en échec, non servi ou perdu et excédent rendus au payeur, autorisation d'élagage |
| set_object_policy(namespace, expected_epoch, policy_commitment) | propriétaire | époque finalisée monotone et politique bornée ; époque périmée / non autorisé | ObjectPolicyUpdated |
| fund_service_lane(reservation, provider, budget, nonce) | payeur | fournisseur assigné, nonce frais, plafond agrégé du portefeuille et fonds retenus ; non autorisé / hors budget | ServiceLaneFunded |
| redeem_service(lane, voucher) | fournisseur de la voie, directement ou par un mandataire autorisé qui appelle en tant que fournisseur ; bénéficiaire du paiement fixe | signature / domaine / plage ; séquence strictement croissante et compteurs non décroissants ; montant exact au tarif épinglé, supérieur au payé et dans le budget ; Closing exige une hauteur finalisée connue ≤ échéance, quelle que soit l'heure de signature ; uniquement le delta cumulatif ; rejeu / réclamation excessive / réclamation expirée / horloge inconnue | ServicePaid |
| close_service_lane(lane) / finalize_service_lane(lane) | le payeur pour clore ; tout appelant pour finaliser | borne fixe à l'inclusion de la clôture ou à la fin de la réservation si elle est antérieure ; échéance épinglée = borne + fenêtre de réclamation ; préserve l'emplacement et le séquestre ; ne rembourse exactement le séquestre restant qu'avec une hauteur finalisée connue > échéance ; non autorisé / réclamations en attente / horloge inconnue | ServiceLaneClosing / ServiceLaneClosed |

<small>Morceau 177 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### G.6 Interface de règlement de la politique de service FCU

| Extrinsèque | Origine | Effet | Erreurs principales |
| --- | --- | --- | --- |
| register_fcu_service_profile(profile, qualification) | Root | Valide l'identité mesurée modèle / racine / décodage, la concurrence du pilote et le budget d'admission ; ajoute une révision de qualification immuable, indexée par l'empreinte du profil et des preuves ; une révision identique est idempotente | FcuInvalidServiceProfile ; FcuInvalidQualification ; FcuQualificationConflict |
| set_fcu_service_profile_status(profile_hash, status) | Root | Fixe l'état admis, retiré ou en pause d'urgence, sans remplacer les octets du profil ni de la qualification | FcuServiceProfileUnknown |

**R12.5q — Interface de règlement FCU.** L'admission et le retrait d'un profil, ainsi que la révocation d'urgence, **DOIVENT** exiger
l'autorité de gouvernance existante. Le financement **DOIT** lier de façon atomique le profil vendu,
la fenêtre UTC et la capacité qualifiée à l'échelle du mineur, et verrouiller R séparément de P et de la caution.
La soumission d'une créance **DOIT** exiger des données authentifiées d'exécution vérifiée et de bénéficiaire.
La finalisation **DOIT** consommer l'éligibilité finalisée et l'ordre de règlement authentifiés ;
l'état de la créance, F/C, le débit de la réserve et le crédit du bénéficiaire d'origine **DOIVENT** être validés de façon atomique,
ou tous rester inchangés. Le transfert, la clôture et le défaut **DOIVENT** consommer le point de contrôle canonique
travail / reçu / barrière, tout en conservant les créances monétaires historiques. Aucune nouvelle
interface **NE DOIT** contourner R12.5g/h ni les gardes existantes de litige, de DA et de défaut.

### Annexe H — Matrice de conformité et d'état d'implémentation

Le lieu unique de l'**état d'implémentation** (tenu hors du corps normatif, §0). Légende des états :
`LIVE` implémenté · `PARTIAL` partiellement implémenté · `PLANNED` conçu, non câblé · `GAP`
non traité / non spécifié · `OOS` hors du périmètre du protocole, par conception. Cette annexe est informative et suit
la base de code ; l'*exigence* normative est toujours la section citée.

<small>Morceau 178 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### H.1 Protocole central

| Exigence / mécanisme | § | État | Chemin dans le code · suivi |
| --- | --- | --- | --- |
| Preuves publiques des affirmations | §0 | PENDING : liasse privée Lean/Quint reproduite sous des hypothèses nommées ; la liasse publique des sources et des exécutions attend l'octroi d'une licence logicielle ; le raffinement vers l'implémentation et les preuves empiriques restent ouverts | whitepaper/yellowpaper-attribution.md ; revue avant publication #1491 ; liasse de preuves #1492 |
| Production de blocs BABE + finalité AlephBFT (blocs de 1 s) | §2 | LIVE | pallet_aleph (idx 104) ; finality-aleph ; devnet à 4 validateurs |
| Échantillonnage VRF du comité à chaque rotation | §2.3, §15.4 | PARTIAL SOURCE : la fenêtre VRF par bloc à révélation tardive de R15.4b, le repli sur fenêtre vide signalé par avertissement et par événement, et le domaine v2 sont câblés (#3646) ; le déploiement reste distinct. Tirage DIVERGENT : pondéré par la mise en jeu jusqu'au passage au tirage uniforme parmi les sièges disponibles (#3656). Un vivier ≤100 renvoie tout le monde ; le repli sur la seule mise en jeu abandonne la récence chaque fois qu'aucun validateur actif ne satisfait à la fois le plancher de mise en jeu et la récence (y compris tout validateur au travail récent situé sous le plancher) ; preuve de capture et de taille minimale GAP (E.42) | hp_consensus::sample_committee_weighted ; validators::poui_committee_sampled ; runtime PouiCommitteeAdapter ; aleph::PendingCommitteeSeed · #448/#848 |
| Porte de comité fondée sur la vivacité de la vérification (R2.4, R15.4c) | §2.3, §15.4 | PARTIAL SOURCE : #3272 exclut la télémétrie de prouveur des deux sélecteurs de comité et du classement de rotation, en conservant l'amorçage sur la seule mise en jeu, signalé par avertissement, avec une éligibilité par tâche primaire à faux. LastVerifiedWork et son rappel de prouveur restent de la télémétrie. La qualification finale des sources et le déploiement sont des portes distinctes ; la correspondance Quint est explicitement reportée à la demande de l'utilisateur et les deux affirmations de confiance sur le comité restent TODO ; pas de tâches émises par le protocole ni de client d'attestation (E.52), et E.42 reste ouvert | validators::active_miner_views / do_rotate ; runtime ValidatorWorkRecorder / PouiCommitteeAdapter · D-0439 · #3272/#1552/#1554 |

<small>Morceau 179 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Exigence / mécanisme | § | État | Chemin dans le code · suivi |
| --- | --- | --- | --- |
| Capital Sybil du comité : mise en jeu propre et adossement | §2.3, §15.2 | PARTIAL : D-0530 interdit la mise en jeu déléguée par des tiers (mise en jeu propre uniquement), alors que le runtime expose encore les chemins hérités delegate / sponsor_validator, en attente de nettoyage. La porte du comité compare total_stake (propre + déléguée + parrainée) à effective_minimum_stake(). Cet adossement est désormais un capital distinct : toute admission dans miner-staking et dans validators exige que le solde du compte couvre l'ensemble de ses positions de mise en jeu, et un seul gel partagé du registre de mise en jeu retient leur somme, parce que les gels se recouvrent au lieu de s'additionner. Un compte qui devait déjà plus qu'il ne détenait avant ce gel reste entièrement gelé, mais sous-adossé tant qu'il n'est pas complété. GAP : la mise en jeu propre est contrôlée par rapport au plancher à register / rejoin, et d'après la caution enregistrée lors de la promotion depuis la file ; MinSelfStakeRatio n'est contrôlé qu'à l'ajout d'adossement, et une confiscation pour faute de disponibilité est imputée d'abord sur la mise en jeu propre, tandis que un_jail rétablit sans nouveau contrôle, sauf sur les versions où D-0528 est activé, où il rétablit le plancher engagé comme rejoin (E.42) | validators::{delegate, sponsor_validator, register, refresh_stake_ledger, do_rotate, un_jail} ; do_slash_fraction ; runtime StakeLedgerFreeze · #848 |
| Complément de mise en jeu propre d'un validateur en file | §15.2, §15.5 | GAP : register engage exactement le minimum effectif ; un solde libre supplémentaire n'augmente pas la mise en jeu propre enregistrée. rejoin ne complète que les validateurs exclus pour indisponibilité prolongée : un candidat en file situé sous un plancher relevé reste donc différé jusqu'à ce que le plancher baisse ou que l'enregistrement soit remplacé. L'admission d'adossement est bornée par la mise en jeu propre enregistrée | validators::{register, rejoin, do_rotate, delegate, sponsor_validator} · #1967 |
| Cautions d'enregistrement parrainées (R6.1a) | §6.1, §15.2 | PARTIAL : le code source est en place ; activé par une option de compilation dans les runtimes du devnet (volta) et du testnet (l'option seule est une erreur de compilation ; la CI vérifie que le nœud mainnet aux options par défaut le signale désactivé) ; les retenues fongibles propres au parrain peuvent encore recouvrir son principal gelé (E.32) | miner_staking::{sponsor_register_miner, sponsor_top_up, deregister_miner, is_capacity_bonded} ; validators::{sponsor_register_validator, sponsor_top_up, deregister, do_rotate, rejoin} ; miner_slashing::slash_audit_forfeit · #2676 |
| Trois sous-preuves de sûreté | §2.3 | GAP : le pont capture de sièges / comité sous-dimensionné / amorçage reste ouvert (E.42) | q14-*-proof.md ; CommitteeSampling.lean, conditionnel |
| Fork GHOSTDAG/PoW retiré ; GRANDPA retiré | §2 | LIVE | consensus/ supprimé ; D-0401 |

<small>Morceau 180 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Exigence / mécanisme | § | État | Chemin dans le code · suivi |
| --- | --- | --- | --- |
| Miroir des sources des modèles Studio | §3–§9, §11–§13 | PUBLISHED : export natif et importable du projet Studio, qui conserve les 190 composants, les 39 sources de modèles actives, leur module utilitaire partagé et le verrou du projet ; l'intégrité de l'export natif, les contrôles de types et les scénarios de la branche principale active sont exigés en CI, de même que six propriétés bornées de rétention et d'échéance finalisée et huit mutations de gardes ; la correspondance avec l'implémentation et une vérification comportementale plus large restent PENDING. Exporter ne fait passer à l'état vérifié ni une exigence ni une case de la matrice de preuves | Instructions d'import du projet, index des sources et limites ; provenance de l'export · #3288 |

#### H.2 Vérification (§3)

<small>Morceau 181 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Exigence / mécanisme | État | Chemin dans le code · suivi |
| --- | --- | --- |
| Attestation TEE (DCAP/dstack), rapport d'attestation (*quote*) → report_data | LIVE (essai de bout en bout, e2e, sur TDX en attente) | pallets/verifiers/dstack ; tee-bridge |
| model_hash mesuré — empaqueteur reproductible + porte sur la racine du registre + lecture de RTMR3 par le vérificateur | LIVE (extension de RTMR3 dans la CVM PLANNED) | [tools/modelpack] ; pallets/pallets/model-registry ; pallets/verifiers/dstack · D-0404 |
| Identité content-v1 (R3.2a–R3.2c) — contrôle préalable des métadonnées, chargeurs acceptant l'un ou l'autre schéma, contrôle fichier par fichier en flux, table de fichiers en DA | PARTIAL (envoi en DA en une seule passe pendant le chargement PLANNED, #3326 phase 2) | sdk/typescript/src/model-loader/ (hf-preflight.ts, file-table.ts, verify.ts) ; sdk/cli/src/commands/model-onboard.ts ; infra/miner/vllm-toploc/service.py · D-0535 |
| Liaison de la sortie (output_hash) + liaison de la politique de décodage | LIVE | report_data ; PendingProof ; OutputHashMismatch ; ENG-36 |
| TOPLOC, niveau 2 (engagement exigé ; borne d'erreur de bout en bout ouverte) | PARTIAL | code de présence et de bande LIVE (préremplissage) ; couverture du décodage ouverte, pont protocole-preuve + matrice adverse GAP (E.43) · D-0431/D-0501 |
| Réexécution de niveau 3 / jeu de litige de session | PARTIAL | confiscation LIVE (pallet_miner_slashing) ; base à un seul tour LIVE ; borne logarithmique du nombre de rondes PROVEN ; bissection par le milieu en plusieurs rondes LIVE (open_bisection_dispute, respond_bisection, challenge_bisection) ; voie de réexécution indépendante PLANNED (E.53) |
| Voie des contrôleurs par réexécution (R3.5d : les contrôleurs réexécutent, les validateurs vérifient + cosignent) | PLANNED : le contrôleur livré refait le préremplissage à l'intérieur de la tour de guet du validateur (E.53) | compute-channel report_toploc_mismatch ; sdk/typescript/src/compute-channel/toploc-checker.ts · D-0439 · #1553 |
| Crédit par quorum BFT des validateurs, niveau 4 | LIVE | flop-poui submit_validator_attestations ; registre d'oracles retiré · D-0414 |
| Profil canonique de format de transmission et de rejet + vecteurs publics Rust/TS/Python | PARTIAL : formats et vecteurs LIVE ; application du domaine de tâche côté producteur et validateur, et profil de reprise des reçus hérités, ouverts (E.51) | Annexe F ; wire-format-v1.json ; compute-channel ; encodeurs des SDK · D-0505 |
| Recadrage « TEE facultatif » (plancher indépendant du TEE ; TEE = niveau HARD facultatif) | DECIDED | D-0432 |
| Voie de règlement sans TEE (SOFT) de bout en bout | PARTIAL : l'entrée en calibration SOFT, l'intégration de modèles non attestés (flop model onboard --soft) et les clés persistantes de signature de session sans TEE sont en place ; l'enregistrement d'un mineur exige encore un TeeType ; le taux de contrôles inopinés, l'exclusion du plancher de demande et les litiges de la voie des contrôleurs restent ouverts | hw-calibration ; model-registry ; miner-worker · E.33 · #650 |

<small>Morceau 182 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### H.3 Comptage, dimensionnement, DA (§4–§5)

| Exigence / mécanisme | État | Chemin dans le code · suivi |
| --- | --- | --- |
| Moteur de comptabilité G_n du travail de référence (MoE + attention, épinglé par KAT) | LIVE | hp_poui::flop_meter ; parité Rust⇄Python |
| Émission par le runtime du g_n de travail de référence dans report_data | LIVE | attestor ; le câblage du compteur par tour reste distinct de la déclaration signée |
| Garde-fou de débit qui ne fait que rejeter | LIVE | PouiGnThroughputCeilingGflopsPerSec · D-0405 |
| Plafond MLPerf par GPU / plancher de sous-déclaration | PARTIAL | flop_meter (s'active là où l'identifiant du GPU et les nombres de tokens sont liés) |
| Taxonomie des unités entières de G_n | LIVE : contrôles de format de transmission et de règlement ; le compteur de référence, l'invité d'audit RISC0 et les SDK rejettent les valeurs hors largeur au lieu de les écrêter | §4 R4.4 ; floor(F_eff/10⁹) entier ; u64 en direct, u128 en session ; hp_poui::flop_meter::gn_from_flops ; zk-audit-guest MeterOverflow · D-0505 |
| Remise de règlement tenant compte du cache | PLANNED | la v1 facture l'intégralité du prompt et du contexte ; remise liée à une preuve E.22/#1153 |
| DA souveraine — protocole en chaîne + plomberie DataRef | LIVE | pallet_da_registry |
| Budget de disponibilité, d'anti-*grinding*, de réparation et de rétention de la DA | GAP — PENDING E.47 | #1497 |
| Audits DA en cours au retrait d'un bail ou à l'élagage | GAP — PENDING E.47 | remove_blob laisse Audits/PendingAudits ; un fournisseur qui a déjà abandonné le fragment manque l'audit et est confisqué après la finalité · #1497 |
| DA souveraine — service hors chaîne des validateurs (codage RS, service, audit) | PARTIAL | services/da-validator/ (essai de bout en bout, e2e, sur devnet adossé à un nœud, en attente) |
| Devoir de DA du protocole ; servir ou être confisqué ; poids sous bail + dépôt remboursable (§5.3) | LIVE | D-0402/D-0407/D-0412 |
| Objets d'agent chiffrés payants, têtes de mémoire, capacités, séquestre de stockage et bons de récupération (§5.4) | PARTIAL, sur les réseaux de développement uniquement (R5.4q) : le pallet paid-storage tourne à l'index 108 du runtime, derrière l'option paid-storage-unratified réservée au devnet, avec le plan de données payant de da-validator et le SDK TypeScript ; le loyer est libéré sans audit de garde (UnratifiedNoAudit). ACTIVATION en production BLOQUÉE par E.54/E.47 | D-0506, D-0512 ; pallets/pallets/paid-storage/, services/da-validator/src/paid/, sdk/typescript/src/paid-storage/ ; SDK Python : codec de format de transmission uniquement ; #1564, #1565, #1566, #1567, #1568, #1569 ; tranches #1832–#1842 |
| Invariants Lean de comptabilité, d'autorité et de passif historique du stockage payant (§5.4) | PARTIAL : contrats provisoires non bornés et contre-modèles ; arrondi par emplacement et par tranche ratifié par D-0524 ; composition complète et conformité du runtime PENDING | lean-proofs/FlopSpecs/PaidStorage{Arithmetic,Settlement,Liability}.lean, PaidMemoryAuthority.lean ; #2397 ; D-0524/#1965 sort de l'arrondi, E.54 ratification #1565, versement #1837, conformité #1569 ; les preuves existantes du devoir de DA du protocole ne déchargent pas le passif payant |

<small>Morceau 183 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Exigence / mécanisme | État | Chemin dans le code · suivi |
| --- | --- | --- |
| Modèles Quint du cycle de vie, de l'adversaire et de la conformité du stockage payant (§5.4) | PARTIAL : les modèles de cycle de vie, d'autorité, d'admission, de loyer et de voie tournent en CI (invariants échantillonnés, non exhaustifs) ; raffinement vers le runtime PENDING | studio-specs/reference-paid-deal/reference_paid_deal.qnt, studio-specs/reference-memory-authority/reference_memory_authority.qnt, studio-specs/reference-paid-storage-admission/reference_paid_storage_admission.qnt, studio-specs/reference-paid-storage-rent/reference_paid_storage_rent.qnt, studio-specs/reference-service-lane/reference_service_lane.qnt et fichiers voisins ; scripts/python/verification/paid_storage_verify.py (quint.yml) · #2142 ; raffinement #1569 |
| Contrats de référence Studio complémentaires | PARTIAL : 28 noms de propriétés demandés modélisés ; contrôles gardés bornés et contre-exemples consignés ; cinq lacunes de contrat explicites et le raffinement vers le runtime restent PENDING | studio-specs/, résultats des propriétés ; scripts/quint_studio_reference_verify.py |
| Simulation du marché agents / validateurs et de la solvabilité du stockage payant (§5.4) | PARTIAL : modèles TypeScript et Julia du marché du stockage et de la solvabilité des validateurs, avec des résultats de scénarios à graine fixée ; ce n'est pas un tarif de lancement (ratification du tarif #1565) | ai-agent-simulator/src/model/storage-market.ts, ai-agent-simulator/julia/src/StorageMarket.jl · #2152 |
| Service d'indexeur à l'épreuve des réorganisations (préfixe finalisé) | PARTIAL | IndexerReorgSafety.lean (correctif de politique en attente) |

#### H.4 Primitives, calibration, acquisition progressive, émission (§6–§9)

<small>Morceau 184 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Exigence / mécanisme | État | Chemin dans le code · suivi |
| --- | --- | --- |
| balances / multisig / proxy / staking / vesting (délégation à un opérateur dépréciée selon D-0530) | LIVE | pallets respectifs · D-0408/D-0530 |
| Mise en jeu propre du mineur proportionnelle à la capacité (linéaire, sans plafond) | LIVE (valeur provisoire) | miner-staking · D-0418 |
| Couche déclarative de conditions de dépense ; séquestre à N parties ; capacités | PARTIAL | D-0417 (prédicat Policy de has-station LIVE : feuilles Hash/Sig/Before/After/Point sous And/Or/Threshold(k) ; N parties et capacités PLANNED) |
| Clés de session d'agent + plafonds + disjoncteur | LIVE (le verrou de R6.2c survit à l'appel qui le déclenche ; un lot atomique englobant qui échoue plus tard l'annule tout de même) | session_keys, agent_wallet |
| Entrée par banc d'essai de 10 minutes (SOFT/HARD), dépôt d'abord | LIVE | hw-calibration · D-0433 |
| Inventaire multi-GPU (SKU,count) + plafond HARD agrégé | LIVE | hw-calibration · D-0433 |
| Bail de sept jours ; superviseur de renouvellement au redémarrage et à l'expiration | LIVE | hw-calibration, miner-worker · D-0433 |
| Paquets de calibration chronométrés, choisis par l'émetteur | LIVE | synthetic-tasks, poui-oracle · D-0433 |
| Dyno hérité en trois phases | REMOVED | D-0433 |
| Dégradation statistique glissante / rétrogradation | PLANNED | E.22 |
| Dérive : EWMA / cartes de contrôle + plafond MLPerf | PLANNED | E.22 |
| Acquisition progressive conditionnée à la performance R_p² + interruption | LIVE (force_create_grant par Root contourne la référence du §7) | work-vesting |
| Instantané de conversion de l'ère T et allocation par cohorte (§8.2) | PARTIAL (pools de cohorte appliqués ; pondérations par tâches achevées et par jours d'activité retirées, comme l'exige R8.4 ; plafonds de score et agrégation ouverts dans E.38 ; la durée de saison configurable de R8.5a est seulement spécifiée) | ai-agent-simulator/src/model/testnet-conversion.ts ; docs/plans/ERA_T_TO_ERA_0.md · #1174, #257 |
| Financement et attributions des airdrops de genèse (§8.2) | PARTIAL (pont de genèse absent ; les appels d'attribution existants émettent) | scripts/python/utils/genesis_allocator.py ; airdrop-vesting · #1175 |

<small>Morceau 185 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Exigence / mécanisme | État | Chemin dans le code · suivi |
| --- | --- | --- |
| Réclamations d'airdrop, calendrier de déblocage et dépense de calcul verrouillée (§8.2 R8.7, R8.8) | PARTIAL (les réclamations utilisent la finalité et la dépense de calcul verrouillée est câblée ; le pallet fait encore acquérir tous les niveaux linéairement, avec l'ajustement à la performance des mineurs, retiré, et update_miner_performance, et il laisse n'importe quel niveau dépenser du principal verrouillé ; ni quart à la genèse, ni crédit de déblocage gagné par le travail, ni déblocage linéaire des attributions Validator dès la genèse sur validator_unlock_duration_blocks selon D-0539 (#3654) ; ni crédit de dépense ni plafond de dépense pour les attributions Agent, et les remboursements de compute-channel regèlent jusqu'à concurrence du principal verrouillé qu'un canal a prélevé, et annulent la clôture s'ils n'y parviennent pas. La mise en jeu propre d'un mineur sur une attribution encore gelée repose sur le recouvrement des gels AirdropVesting et MinerSelfStake, mais miner-slashing et validators n'abaissent que leur propre gel de mise en jeu avant de transférer le produit : une confiscation qui atteint le principal gelé d'une attribution échoue donc aujourd'hui) | airdrop-vesting ; agent-wallet ; compute-channel · #1175 |
| Tâches fantômes : émission chiffrée + canari d'exactitude à réponse connue | LIVE | synthetic-tasks ; discrimination statistique entre dérive et triche PLANNED |
| Émission / division par deux / subvention | LIVE | block-rewards, flop-subsidy · D-0436/D-0421/D-0408/D-0435 |
| Répartition égale par siège entre validateurs, sans prime de comité (§9.1 R9.5) | DIVERGENT : le runtime répartit selon total_stake, avec une prime de comité de 1,1× (FINALITY_COMMITTEE_PREMIUM_WEIGHT_PPM, dépréciée) | validators::distribute_consensus_reward · D-0539 · #3655 |
| Liquidité des récompenses à l'émission (§9.1 R9.13) | PARTIAL (la jambe des mineurs, la subvention Labs/Foundation et les versements de mise en jeu parrainée sont liquides, comme exigé ; les jambes des agents et de la mise en jeu s'accumulent dans des comptes de pool jusqu'à ce que E.40 ratifie leur distribution. DIVERGENT par rapport à D-0539 : la jambe des validateurs est versée liquide à 100 %, sans caution ni verrou validator_reward_bond_ppt (#3655), et le runtime compose encore le plancher de référence de +9 %/an, plafonné à 1 % de l'émission, si bien qu'une mise en jeu inchangée peut passer sous le plancher qui croît et quitter le comité dès le premier palier annuel (#3655)) | block-rewards → runtime ValidatorConsensusRewardSplit → validators ; flop-subsidy · #1356 |
| Répartition des frais de transaction (brûlage de 0 % / 100 % à l'auteur, R9.6) | LIVE | BurnFees = 0 / AllFeesToAuthor = 100 · D-0529 · #1945/#2792 |
| Gouverneur de survie (les deux amortisseurs) | PARTIAL (OFF par défaut) | params::governor · D-0410 |

<small>Morceau 186 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

#### H.5 HTLC, invariants, sessions, gouvernance, validateurs (§10–§15)

| Exigence / mécanisme | État | Chemin dans le code · suivi |
| --- | --- | --- |
| Dénomination et comptabilité des quantités de FCU (§12.5, D-0534 ; R12.5a, R12.5b) | PARTIAL : la comptabilité à terme en G_n entiers, le travail restant calculé comme le quota moins le travail livré vérifié, et l'arithmétique contrôlée sont dans le code source du runtime ; l'admission primaire des FCU reste coupée (R12.5g, R12.5h) | compute-channel::forward ; pallets/runtime/zkverify/src/fcu.rs · #3262 |
| Propriété et lots de FCU (§12.5, D-0534 ; R12.5c) | PARTIAL : les transferts fractionnaires entre détenteurs, avec le plancher fcu_lot_fraction_ppm et un nombre de détenteurs borné, sont dans le code source du runtime ; inactifs tant que l'admission primaire est coupée | compute-channel::forward (transfer_forward_units) · #3262 |
| Paiement primaire et secondaire des FCU (§12.5, D-0534 ; R12.5d) | PARTIAL : l'annonce atomique et la revente par exécution, avec une comptabilité distincte du prépaiement et de la caution, sont dans le code source du runtime ; inactives tant que l'admission primaire est coupée | compute-channel::{list_forward_units, fill_forward_listing} · #3262 |
| Obligation de service des FCU (§12.5, D-0538 ; R12.5e) | GAP : aucune prétention de conformité pour la borne de 1 000 ms par segment accepté ; elle demande une mesure indépendante des temps (R12.5k) et la qualification physique du pilote (R12.5g), toutes deux en attente. Ports de mesure des temps dans le SDK uniquement | sdk/typescript/src/compute-channel/fcu-timing.ts · #3107 |
| Série calendaire de livraison des FCU (§12.5, D-0536 ; R12.5f) | PARTIAL : arithmétique de l'horizon de réservation, de D+1 à D+14 à midi UTC, dans le SDK et en Lean ; le cycle de vie financier du runtime n'est pas encore en UTC (voir la ligne « Objet à terme FCU ») | sdk/typescript/src/compute-channel/fcu-profile.ts ; FlopSpecs/FcuServing.lean · #3107 |
| Preuves d'activation des FCU (§12.5, D-0538 ; R12.5g) | PARTIAL : l'activation reste bloquée par une capacité de disponibilité native, fausse par défaut, qui bloque le financement primaire et la levée de pause par Root ; la politique de service implémentée, le profil épinglé, l'économie calibrée et la qualification physique du pilote qu'elle exige sont tous en attente | compute-channel::forward ; pallets/runtime/zkverify/src/fcu.rs · #3111 |
| Pause et vidange des FCU (§12.5, D-0537 ; R12.5h) | PARTIAL : l'admission primaire est en pause par défaut (FcuPrimaryAdmissionsPaused) et Root la règle avec set_fcu_primary_admissions_paused ; un financement primaire en pause est rejeté avant tout mouvement d'argent ; des observations d'événements de pause indexées et à l'épreuve des réorganisations sont préparées, l'intégration à l'indexeur de production est GAP | compute-channel::{forward, set_fcu_primary_admissions_paused} · #3111 |

<small>Morceau 187 — traduit à la main, sans achat.</small>

| Exigence / mécanisme | État | Chemin dans le code · suivi |
| --- | --- | --- |
| Objet à terme FCU (§12.5, D-0538 ; R12.5i, R12.5j, R12.5k, R12.5l, R12.5m, R12.5n, R12.5o, R12.5p, R12.5q) | PARTIAL : la comptabilité, les transferts fractionnaires, la revente atomique, les instantanés au moment du financement, l'indexation du cycle de vie et l'activation gardée sont en place. La préparation côté SDK d'un profil exécutable et de l'admission, ainsi que l'arithmétique de l'horizon de réservation, sont présentes ; le code source du runtime ajoute des registres immuables de profils et de qualifications, gouvernés par Root, et un horodatage UTC du bloc courant tiré de l'inhérent Timestamp validé. Son engagement de profil, SDK et natif, partage un vecteur à réponse connue ; les révisions vendues ne peuvent pas changer de prix. Une capacité de disponibilité native, fausse par défaut, bloque le financement primaire et la levée de pause par Root tant que l'intégration du service et de la garde est incomplète, sans désactiver la lecture des paramètres historiques ni les créances existantes. Lier le financement primaire à ces enregistrements et convertir en UTC tout le cycle de vie financier du FCU restent GAP. L'horodatage est une donnée d'inclusion, non une preuve de finalité BFT : l'autorité de service doit le lire dans la chaîne finalisée par BFT et vérifiée du client du nœud, jamais dans une tête annoncée ni par repli sur la tête de chaîne. La coordination des détenteurs dans le SDK réserve désormais le travail en attente par un CAS durable et des décisions signées ; ses adaptateurs de production pour la chaîne, la charge de travail et les barrières restent GAP. La pause et la vidange du service commandées par le mineur, un client de demande pour l'agent et un journal durable local sont préparés ; le code source du runtime ajoute une porte financière primaire distincte, commandée par Root et en pause par défaut, ainsi que des observations d'événements de pause indexées et à l'épreuve des réorganisations. L'intégration d'un exécutant de production, et celle d'une autorité de service et d'un indexeur authentifiés, restent GAP. La comptabilité de livraison vérifiée du SDK consomme désormais une seule fois le travail correct disponible, indépendamment du temps, et conserve les transitions de créance SLA du bénéficiaire d'origine, avec des crédits uniquement finalisés et le grèvement de la réserve. L'adaptateur natif de financement et de paiement de la réserve, le journal et les barrières de production canoniques, la confiance indépendante dans les temps et la qualification GPU et économique restent GAP ; ces ports du SDK ne sont pas une frontière monétaire faisant autorité. La finalisation des créances par le SDK vérifie aussi l'ordinal précédent authentifié, et la libération de la capacité du mineur exige un point de contrôle terminal calcul / reçu / barrière. Des scénarios synthétiques de service et d'économie, à 32 graines, exercent l'inventaire daté, les nouvelles tentatives, le maintien du bénéficiaire, les plafonds de crédit et les coûts de portage de la réserve et des témoins ; ils ne valent qualification ni pour les GPU ni pour le marché. Des modèles formels du profil natif / UTC et du service synthétique apportent 37 contrôles d'invariants échantillonnés, plus des régressions sur les actions et les mutations de réservation ; la composition native complète financement / garde / UTC financier reste GAP (voir le périmètre de vérification). Les preuves arithmétiques en Lean ne prouvent ni le service physique ni le raffinement du runtime | compute-channel::{forward, traits} ; sdk/typescript/src/compute-channel/fcu-profile.ts ; sdk/typescript/src/compute-channel/fcu-serving.ts ; sdk/typescript/src/compute-channel/fcu-timing.ts ; sdk/typescript/src/compute-channel/fcu-agent.ts ; pilote d'agent ; FlopSpecs/FcuServing.lean ; FlopSpecs/FcuEconomics.lean ; veil/FlopVeil/ForwardComputeUnit.lean ; research/fcu_object.py · #3262/#3107/#3111 |

<small>Morceau 188 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Exigence / mécanisme | État | Chemin dans le code · suivi |
| --- | --- | --- |
| HTLC de la jambe FLOP : création, encaissement, remboursement ; profils de paires inter-chaînes | Mécanique locale LIVE ; toutes les directions de paire implémentées sont seulement des cibles — conformité PENDING E.48 | has-station ; qualification des paires #1498 |
| Remboursement FLOP sûr vis-à-vis de la finalité ; porte de relais FLOP avec permission | Mécanique locale LIVE ; liaison et finalité au niveau de la paire PENDING E.48 | has-station::refund_htlc (porte d'échéance sur le préfixe finalisé ; refund_final_safe en Lean) ; RegisteredRelayers |
| Invariants de l'économie des agents (INV-02, nonce de session INV-S01, atomicité des versements INV-M06) | LIVE pour INV-02, INV-S01 et INV-M06 ; fail_task retiré avec le chemin par tâche | agent_wallet SessionCapExceeded ; session_keys InvalidSessionNonce ; compute-channel payout_settlement |
| Liste d'autorisation de pallets INV-S03 ; révocation immédiate INV-S05 | LIVE : appels directs contrôlés ; enveloppes d'appel connues du runtime rejetées pour toute session ; révocation immédiate | session_keys::execute_via_session rejette Utility, Proxy, Multisig, Sudo, Scheduler, EmergencyOverride et le pallet des clés de session lui-même (nom dans le runtime : FlopSessionKeys) ; revoke_session met active = false · #1949 |
| Porte de vraisemblance du G_n de session + somme authentifiée des tours soumis | Arithmétique et authentification LIVE ; garantie d'exécution GAP (E.43/E.44) | GnSink::validate_session_gn ; verified_work_from_turns · #455 |
| Paiement de canal du profil actuel sans crédit de travail public (R11.2b) | LIVE, paiement seul ; futur crédit audité et récupération historique OPEN (E.44) | payout_settlement ; payout_forward_settlement ; resolve_unrecoverable_transcript_inner ; tests cooperative_work_credit du runtime · #2375 (identifiant de décision en attente) |
| Sessions : le chemin coopératif compte 2 inclusions principales ; coût variable selon les tours, le chemin et les preuves ; capacité réservée ; répartition des frais 85/15 | Mécanique LIVE ; répartition des frais 85/15 RATIFIED (D-0525, #2702) ; mécanisme de capacité PENDING ; octets sérialisés PARTIAL ; retrait PROPOSED (ratification en attente) ; banc d'essai et réseau GAP (E.44/E.46) | pallet_compute_channel · D-0403/D-0502/D-0525/#1496/#2702 |
| Règlement terminal en cas de perte de DA (R13.0c / V4) | GAP : le versement sur reçu du code contredit la règle de remboursement intégral de D-0430 ; un tarif manquant entraîne désormais un rejet (SettlementTariffMissing), sauf pour un canal hérité d'avant la v2, que le drapeau de migration convertit une seule fois | compute-channel::resolve_unrecoverable_transcript_inner, settlement_tariff_pay · #1948 |
| Partage en trois d'une clôture en échec ou anticipée (φ) | PARTIAL : le tarif P, le remboursement (1−φ)(E−P) et le partage tout ou rien sont câblés, mais le runtime brûle encore la jambe φ·(E−P) (burn_from vers TotalBurned, rapporté dans Settled.burned) au lieu de la transférer à FLOPFoundationAccount, comme l'exigent R12.1d et R9.10 selon D-0529 | compute-channel payout_settlement · D-0422/#598 · D-0529 · #3197 |
| Qualité pour agir en litige (agent + validateurs) | LIVE | ValidatorSet::is_active_validator · #591 |

<small>Morceau 189 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Exigence / mécanisme | État | Chemin dans le code · suivi |
| --- | --- | --- |
| Bissection récursive des litiges au-delà d'un seul tour | LIVE : rondes par le milieu, en chaîne, sur des lots réglés complets dont la taille est une puissance de deux ; les autres lots utilisent open_dispute à un seul tour | compute-channel open_bisection_dispute, respond_bisection, challenge_bisection (G.1) |
| Détecteur de collusion entre acteurs du marché + perturbation du mécanisme (R12.3) | PARTIAL : détecteur hors chaîne et canari de perturbation à blanc LIVE ; action sur le mécanisme ouverte | indexer/src/metrics.ts, indexer/src/survival.ts · #1947 |
| Pause ciblée en cas de panne d'attestation (R13.0e / O1) | PLANNED : conçue, non construite | pas d'implémentation dans le runtime ni dans un pallet · #1668 |
| Cadence de réattestation des sessions + prolongation de la durée maximale | PLANNED | E.27 · #682 |
| Retrait du chemin par tâche | LIVE | migration de stockage ; pallet-inference-mempool supprimé |
| OpenGov + piste protocol_upgrade (Root) ; porte de soumission de la Foundation ; suppression de sudo | LIVE (suppression de sudo au moment de la genèse) | governance/tracks.rs ; EnsureFoundationProtocolSubmit (#592) · D-0415/D-0425 |
| Intégration, devoirs et rotation des validateurs | DIVERGENT par rapport à D-0539 (R15.5–R15.5d) : le runtime fait une rotation tous les 30 j, avec promotion LIFO et exclusion sur un score fourni par root, n'a pas de complément sur place et compte l'adossement délégué dans le plancher ; la resélection par session classée selon la mise en jeu, les preuves objectives de SLA et bond_extra relèvent de #3656/#3654. La garde d'ensemble minimal du runtime et l'exclusion bornée sont implémentées ; la politique de plancher, d'amorçage et de lots est PENDING E.56/E.42 | pallet_validators::{ensure_can_remove_from_active, do_rotate} ; tests rotation_never_drains_small_active_sets, minimum_set_guard_rejects_every_removal_before_mutation · D-0416 · #1792, #1711 ; confinement #1727 achevé |
| Table des confiscations des validateurs | LIVE (courbe d'équivoque corrélée PARTIAL ; les preuves de fork AlephBFT et les justifications contradictoires ne sont pas rapportées en chaîne ; les preuves de vivacité sont fournies par root, contrairement à D-0539 ; valeurs des pénalités : E.61) | pallet_validators::do_slash · D-0409/D-0420/D-0539 |
| Registre des cautions des validateurs, sortie de mise en jeu et ordre de confiscation (§15.7 R15.7a–c) | DIVERGENT : deregister et l'exclusion dégèlent aussitôt la mise en jeu propre ; ni registre de verrous, ni sortie gardée par le plancher, ni file de sortie confiscable ; do_slash_fraction n'a pas l'écrêtage sur la mise en jeu propre | pallet_validators::{deregister, do_rotate, do_slash_fraction} · D-0419/D-0539 · #3654 |
| Censure V6 (FOCIL) ; responsabilité des tâches fantômes V8 ; réputation d'attestation O3 ; provenance P3 ; récupération de compte A8 | PLANNED | pallet-account-recovery construit ; câblage en attente (#447, etc.) |
| Vérification par machine de la composition de l'échantillonnage du comité ; cryptographie post-quantique | PARTIAL/OOS : le prédicat de la porte du comité est prouvé, repli d'amorçage compris ; composition de la capture de sièges PLANNED (E.42) ; le quantique est hors périmètre | lean-proofs/veil/FlopVeil/Consensus.lean (committee_poui_gated) ; E.42 — §2.3 ; §12.4 |

<small>Morceau 190 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

| Exigence / mécanisme | État | Chemin dans le code · suivi |
| --- | --- | --- |
| Unités de capacité de session (R11.2) | PARTIAL : le code source est en place (borne sur le temps écoulé ; le retard de finalité antérieur à l'ouverture est exclu) ; la qualification du runtime et le déploiement sont en attente ; le planificateur d'audit par la valeur n'existe que dans le SDK, sans appelant en production pour l'instant | pallet_flop_poui::validate_session_gn_for_class: aggregate_gn * 1000 **Régénérer la matrice de couverture des preuves.** L'adossement par section en recherche, Lean, Quint et Julia est
généré séparément dans `yellowpaper-coverage.md` au moyen de
`just yellowpaper-regen`.

**Attribution par exigence.** Une carte plus fine, au niveau de l'exigence (chaque `R-id` → son théorème Lean / son invariant
Quint / son chemin dans le code Rust), est tenue dans l'index d'accompagnement
`yellowpaper-attribution.md`. Elle est non normative et vit hors de la
spécification, par conception — elle expose un détail des artefacts de preuve et des chemins de code que le corps normatif omet.

### Annexe I — Composition du runtime

L'inventaire de `construct_runtime!` (source : `pallets/runtime/zkverify/src/lib.rs`). **Les index de pallet sont
critiques pour le consensus et l'encodage :** ils préfixent chaque appel et chaque clé de stockage, si bien qu'un changement d'index est
une mise à niveau non rétrocompatible du runtime, qui exige une migration (§14.1). Les index sont des identifiants stables, non une suite —
les trous sont voulus (les index des pallets retirés ne sont pas réutilisés). Cette annexe est normative pour les valeurs des index.

**Cœur / système**

| Idx | Pallet | Rôle |
| --- | --- | --- |
| 0 | frame_system | runtime de base |
| 1 · 2 | scheduler · preimage | entrée en vigueur des décisions de gouvernance / verrou temporel / stockage des gros appels (§14) |
| 3 | timestamp | temps de bloc |
| 4 | balances | comptes de jetons ; dépôt existentiel (§6.5) |
| 5 | transaction_payment | modèle de frais (§4.2, §9) |

**Consensus**

| Idx | Pallet | Rôle |
| --- | --- | --- |
| 6 | authorship | note de l'auteur du bloc |
| 8 · 9 | offences · session_historical | rapports d'infraction / preuves de sessions historiques (confiscation, §11) |
| 10 · 11 · 13 | babe · session · authority_discovery | production de blocs BABE ; clés de session ; découverte des pairs (§2) |
| 104 | aleph | instantané du comité AlephBFT + LastFinalized → FinalizedPrefix (§2, §15.4) |

*Retirés (D-0408) : `pallet_staking` (ancien 7) et `bags_list` (ancien 19) — `validators` (96) est la seule
source d'autorité (§6.1).*

**Gouvernance et utilitaires**

<small>Morceau 191 — le mineur payé pour le premier jet a rendu ce passage en anglais ; il a été traduit à la main.</small>

| Idx | Pallet | Rôle |
| --- | --- | --- |
| 14 | treasury | trésorerie en chaîne (§14) |
| 15 · 16 · 17 | conviction_voting · referenda · custom_origins | OpenGov (§14.1–§14.2) |
| 25 · 26 | bounties · child_bounties | primes de la trésorerie |
| 30–33 | utility · multisig · proxy · identity | appels par lots ; multisignature (§6.1) ; délégation par mandataire (§6.1) ; identité |
| 99 · 105 | emergency_override · emergency_pause | dispositif d'urgence + disjoncteur (§14.1 R14.6) |

**Amorçage (retiré à la passation de la genèse du mainnet)**

| Idx | Pallet | Rôle |
| --- | --- | --- |
| 50 | sudo | Root d'amorçage ; neutralisé + retiré à la suppression de sudo (§14.1 R14.3/R14.5) |
| 51 | vesting | acquisition progressive générique ; peut être retiré une fois l'acquisition terminée |

**Protocole FLOP**

| Idx | Pallet | Rôle · § de la spécification |
| --- | --- | --- |
| 81 | aggregate | racines de Merkle des énoncés vérifiés, pour l'envoi inter-chaînes (§3.6) |
| 83 · 84 | token_claim · crl | réclamations d'airdrop · révocation de certificats |
| 85 | has_station | HTLC + séquestre à prédicat (§10) |
| 86 | flop_poui | vérification des preuves PoI, attestation des validateurs, flop_meter (§3.6, §4) |
| 87 | hw_calibration | plafond de calibration agrégé de l'hôte + bail renouvelable (§7) |
| 88 · 91 | work_vesting · airdrop_vesting | acquisition conditionnée à la performance R_p² (§8) · acquisition progressive des airdrops (§8.2) |
| 89 | synthetic_tasks | tâches fantômes — vivacité + canari d'exactitude (§8.1) |
| 90 | attest | registre partagé des profils d'attestation (§3.6) |
| 92 · 93 | block_rewards · flop_subsidy | répartition de l'émission (§9) · subvention Labs/Foundation de l'ère 0 (§9) |
| 94 · 95 · 106 | session_keys · agent_wallet · agent_identity | délégation de l'agent + plafonds + disjoncteur (§6.2) |
| 96 · 97 · 98 · 100 | validators · miner_staking · delegation_cap · miner_slashing | autorité des validateurs + rotation + confiscation (§15) ; mise en jeu propre des mineurs + confiscation (§6.1, §11 ; delegation_cap et miner_staking::delegate dépréciés selon D-0530) |
| 101 · 102 · 103 | model_registry · da_registry · compute_channel | racines mesurées + épingles de politique de décodage (§3.3) ; DA souveraine (§5.3) ; sessions (§12) |
| 107 | metering_verifier | vérification des certificats de comptage (§4, E.34) |

<small>Morceau 192 — premier jet acheté à un mineur du testnet FLOP, puis relu et corrigé.</small>

**Vérificateurs de règlement** (`160–170`) — **agrégation zkVerify, non des preuves d'inférence** (§3.6) :
`common` (160), `groth16` (161), `risc0` (162), `ultraplonk` (163), `plonky2` (165), `fflonk` (166),
`sp1` (167), `ultrahonk` (168), `ezkl` (169), `tee` (170).

FLOP Network · Présentation du projet
Brouillon · Mis à jour le 2026-10-05

---

## Mentions légales

- **Traduction non officielle, relue une fois, sans seconde lecture.** Elle n'a été ni relue ni approuvée par FLOP Labs. En cas de divergence, l'original anglais fait foi.
- **Texte d'origine.** FLOP Labs, « FLOP Network Yellow Paper », 0.5.0 (draft), 2026 — © 2026 FLOP Labs, publié sous licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr) dans le dépôt <https://github.com/flop-labs/yellowpaper>.
- **Modifications.** Ce document est une adaptation : le texte est traduit en français, les nombres sont écrits à la française, et le texte est découpé en morceaux numérotés. Le texte traduit est celui de la version en ligne, <https://flop.finance/intro/yellowpaper/>, même version 0.5.0.
- **Traduction.** Proposée sous la même licence, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). Méthode et provenance de chaque morceau : `PROVENANCE.md`.
- **Marques.** La licence ne donne aucun droit sur les marques, les logos et l'identité visuelle de FLOP Labs.
- Dépôt de la traduction : <https://github.com/BgeorgesEth/flop-yellowpaper-fr>.
