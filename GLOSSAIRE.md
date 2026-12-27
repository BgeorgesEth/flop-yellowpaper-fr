# Glossaire

Une spécification n'est pas de la prose : un même terme anglais doit toujours donner le
même terme français, y compris quand la langue en aurait préféré un autre. Ce fichier
tranche une fois, et la traduction s'y tient. Toute nouvelle entrée se décide ici avant
d'apparaître dans une page.

Trois règles générales :

1. **Un identifiant du protocole ne se traduit pas.** `HARD`, `PoI`, `HTLC`, `D-0440`,
   `R12.1a`, les noms de champs et les noms de rails restent tels quels. Les traduire
   romprait le lien avec le code et avec la spécification anglaise.
2. **Les nombres passent à la convention française, et leur valeur est vérifiée
   mécaniquement.** Virgule décimale (`2,5 %`) et espace insécable pour les milliers
   (`10 000 FLOP`), avec une espace avant `%`. La règle inverse — garder la ponctuation
   anglaise — avait été posée d'abord, puis abandonnée : `10,000 FLOP` laissé tel quel se
   lit « dix » en français, ce qui est précisément l'erreur d'un facteur mille qu'on
   voulait éviter. La sécurité ne vient donc pas de l'immobilité du texte mais du
   contrôle : `outils/verifier-traduction.py` extrait les nombres des deux versions, les
   convertit en valeurs et compare — une valeur qui change est signalée, quelle que soit
   son écriture.
3. **Une incertitude de l'original reste une incertitude.** Si l'anglais est ambigu, le
   français l'est aussi, et une note de traduction le signale — sans trancher.

## Termes du protocole

| anglais | français | note |
| --- | --- | --- |
| agent | agent | |
| miner | mineur | |
| validator | validateur | |
| compute (nom) | puissance de calcul | « calcul » seul quand le contexte est clair |
| inference | inférence | |
| session request | demande de session | |
| mempool | mempool | usage établi ; pas de traduction |
| model-weight hash | empreinte des poids du modèle | |
| max latency | latence maximale | |
| confidentiality flag | indicateur de confidentialité | |
| fee | frais | |
| settlement | règlement | jamais « installation » |
| challenge (verbe) | contester | |
| challenge (nom) | contestation | |
| adjudicate | trancher | « le réseau tranche » |
| account-based chain | chaîne à comptes | |

## Preuve et matériel

| anglais | français | note |
| --- | --- | --- |
| Proof of Inference (PoI) | preuve d'inférence (PoI) | sigle conservé ; nom en vigueur depuis octobre 2026 |
| Proof of Useful Inference (PoUI) | preuve d'inférence utile (PoUI) | ancien nom, encore présent dans quelques identifiants |
| activation commitments | engagements d'activation | |
| co-signed transcript | transcription cosignée | |
| hardware quote | attestation matérielle | « quote » au sens TEE ; jamais « devis » |
| confidential computing | informatique confidentielle | |
| HARD tier | niveau `HARD` | étiquette du protocole, non traduite |

## Économie et garde des fonds

| anglais | français | note |
| --- | --- | --- |
| escrow | séquestre | |
| escrow pool | pool de séquestre | |
| delegation | délégation | |
| delegate (verbe) | déléguer | |
| proxy | mandataire | |
| staking | mise en jeu | *staking* entre parenthèses à la première occurrence d'une page |
| self-stake | mise en jeu propre | |
| vesting | acquisition progressive | *vesting* entre parenthèses à la première occurrence |
| multisig | multisignature | |
| timelock | verrou temporel | |
| hashlock | verrou à empreinte | |
| HTLC | HTLC | sigle conservé ; glosé à la première occurrence |
| spend-condition layer | couche de conditions de dépense | |
| spend limit | plafond de dépense | |
| airdrop | airdrop | usage établi ; pas de traduction |
| swap | échange | *swap* quand le texte désigne le mécanisme HTLC |
| unlock (verbe) | débloquer | |

## Contestation et sanctions

| anglais | français | note |
| --- | --- | --- |
| challenge game | jeu de contestation | |
| challenge (nom, ce dispositif) | contestation | |
| challengeable | contestable | |
| challenge window | fenêtre de contestation | |
| challenger | contestataire | |
| dispute | litige | le mécanisme discrétionnaire, distinct de la loterie |
| bonded dispute | litige cautionné | |
| bond | caution | |
| frivolous | abusif | « litige abusif » |
| forfeit (une caution) | perdre | |
| lottery | loterie | |
| unbiasable | non biaisable | |
| sampled audit | audit par échantillonnage | |
| spot-check | contrôle ponctuel | |
| audit rate | taux d'audit | |
| slash (verbe) | confisquer | jamais « réduire » |
| slash (nom) | confiscation | |
| serve-or-slash | servir ou être confisqué | |
| burn (nom) | brûlage | |
| full-burn fault class | classe de faute à brûlage intégral | |
| eject | exclure | |
| blacklist | liste noire | |
| upheld (verdict) | confirmé | |
| liveness fault | faute de disponibilité | |
| evidence forgery | falsification de preuves | |
| collusion | collusion | |
| deterrence rule | règle de dissuasion | |
| expected value | espérance | « espérance négative » |
| bisection | bissection | |

## Preuve, stockage, exécution

| anglais | français | note |
| --- | --- | --- |
| commitment | engagement | |
| TOPLOC | TOPLOC | nom du dispositif, non traduit |
| data-availability layer | couche de disponibilité des données | |
| transcript root | racine de transcription | |
| Merkle root / proof | racine / preuve de Merkle | |
| enclave signature | signature d'enclave | |
| turn | tour | un échange dans une session |
| slice | tranche | |
| prefill | préremplissage | *prefill* entre parenthèses à la première occurrence |
| epoch | époque | |
| storage deposit | dépôt de stockage | |
| blob | blob | usage établi |
| calibrated capacity | capacité calibrée | |
| capacity-proportional | proportionnelle à la capacité | |
| SOFT tier | niveau `SOFT` | étiquette du protocole, non traduite |
| VRF | VRF | sigle conservé |

## Frais et rémunération de l'audit

| anglais | français | note |
| --- | --- | --- |
| audit pool | pool d'audit | |
| earmark (nom) | affectation | |
| carve into (des frais) | prélever vers | |
| per-verdict fee | frais par verdict | |
| pool solvency | solvabilité du pool | |
| bounty | prime | |
| settlement payment | paiement de règlement | |
| block-subsidy halving | halving de la subvention de bloc | *halving* : usage établi |
| oracle | oracle | |

## Minage, récompenses, rendement

| anglais | français | note |
| --- | --- | --- |
| G_n | `G_n` | unité du réseau, non traduite |
| compute channel | canal de calcul | |
| SLA | SLA | sigle conservé |
| proof policy | politique de preuve | |
| escrowed payment | paiement sous séquestre | |
| block reward | récompense de bloc | |
| block-reward pool | pool de récompense de bloc | |
| era | ère | « l'ère 0 » |
| floor (d'une récompense) | plancher | |
| capacity exposure bond | caution d'exposition en capacité | |
| surge multiplier | multiplicateur de pointe | |
| governed device ceiling | plafond gouverné par appareil | |
| attested / attestation | attesté / attestation | |
| benchmark throughput | débit mesuré au banc d'essai | |
| opt-in | sur option | |
| leg (d'une répartition) | jambe | « la jambe mineur » |
| residual | solde | ce qui reste une fois les autres jambes prélevées |
| mint (verbe) | émettre | |
| calculator | calculateur | l'outil du site |
| macro simulator | simulateur macro | |
| cost basis | base de coûts | |
| competition path | trajectoire de concurrence | |
| stress signal | signal de tension | |
| ROI forecast | prévision de rendement | |
| opportunity cost | coût d'opportunité | |
| downtime | indisponibilité | |
| execution risk | risque d'exécution | |
| commission | commission | |
| vest (verbe) | s'acquérir | « s'acquièrent linéairement » |
| genesis pool | pool de genèse | |
| distribution ceremony | cérémonie de distribution | |
| verified utilization | utilisation vérifiée | |

## Mots normatifs

Non employés dans les pages d'introduction ; fixés ici avant d'attaquer la spécification,
qui en compte 225.

| anglais | français |
| --- | --- |
| MUST | **DOIT** |
| MUST NOT | **NE DOIT PAS** |
| SHALL | **DOIT** |
| SHALL NOT | **NE DOIT PAS** |
| SHOULD | **DEVRAIT** |
| SHOULD NOT | **NE DEVRAIT PAS** |
| MAY | **PEUT** |
| REQUIRED | **REQUIS** |
| OPTIONAL | **FACULTATIF** |

Ces mots s'écrivent en capitales, comme dans l'original, et chaque page qui en contient
rappelle ce tableau en tête. **Point à trancher :** certaines traductions de spécification
conservent le mot anglais en capitales plutôt que de le traduire, pour qu'aucun lecteur ne
puisse confondre le terme normatif avec le verbe courant. Le choix ci-dessus est un
défaut, pas une décision arrêtée.

## Spécification (*yellow paper*)

Termes fixés à la relecture des premiers morceaux, le 10 décembre 2026.

| anglais | français | note |
| --- | --- | --- |
| extrinsic | extrinsèque | nom masculin ; terme de Substrate, conservé |
| pallet | pallet | terme de Substrate, conservé |
| appendix | annexe | minuscule dans une phrase : « l'annexe A » |
| implementer | implémenteur | |
| rationale & sources | justification et sources | l'encadré non normatif qui clôt chaque section |
| trailer | encadré final | |
| state machine | machine à états | |
| stake | mise en jeu | « avec mise en jeu » pour *staked* ; jamais « staké » |
| delegator | délégant | celui qui délègue ; « délégué » désigne celui qui reçoit |
| publisher | éditeur | le compte qui enregistre un modèle |
| checker | contrôleur | |
| tier | niveau | |
| assurance tier | niveau d'assurance | |
| trust domain | domaine de confiance | |
| fast path | voie rapide | |
| fallback | de secours | |
| root of trust | racine de confiance | |
| metering | comptage | |
| cap | plafond | jamais « limite » |
| floor | plancher | |
| work-gated | conditionné au travail | |
| data availability (DA) | disponibilité des données (DA) | sigle conservé |
| shard | fragment | |
| committee | comité | |
| finalized prefix | préfixe finalisé | |
| quote (TEE) | rapport d'attestation (*quote*) | jamais « citation » |
| Ghost Task | tâche fantôme (*Ghost Task*) | |
| lease | bail | |
| preimage | préimage | |
| happy path | parcours nominal | |
| open item | point ouvert | |
| unbonding | sortie de mise en jeu | |
| dispute window | fenêtre de litige | |
| ack (acknowledgement) | acquittement | |
| burst | rafale | |
| retention | rétention | |
| pin (verbe) | épingler | « épingle » pour le nom |
| prune | élaguer | « élagage » pour le nom |
| enactment | entrée en vigueur | |
| checkpoint | point de contrôle | |
| finality stall | blocage de la finalité | |
| head / tip (de la chaîne) | tête de chaîne | |
| rate limit | limitation du débit | |
| seat | siège | « siège disponible » pour *live seat* |
| safety | sûreté | la propriété du consensus ; jamais « sécurité » |
| realized committee | comité réalisé | « taille réalisée du comité » |
| sampler | échantillonneur | |
| triple moat | triple rempart | |
| stake-splitting / identity splitting | fractionnement de la mise en jeu / d'identité | |
| time-slicing | partage en temps | |
| verification duty | tâche de vérification | |
| capacity reservation | réservation de capacité | |
| epoch tariff | tarif d'époque | |
| service lane | voie de service | `ServiceLane` reste tel quel |
| memory head | tête de mémoire | |
| voucher | bon | « bons cumulatifs » |
| payer | payeur | |
| provider | fournisseur | |
| verification stack | pile de vérification | |
| measured root | racine mesurée | « schémas de racine mesurée » |
| loader | chargeur | le programme qui charge les poids |
| packer | empaqueteur | « image empaquetée » pour *packed image* |
| checkpoint (d'un modèle) | point de contrôle du modèle | les fichiers de poids, distinct du point de contrôle de la chaîne |
| optimistic re-execution | réexécution optimiste | |
| session dispute game | jeu de litige de session | |
| digest | condensé | |
| binding | liaison | « liaison de la sortie », « préimage de liaison » |
| decode policy | politique de décodage | |
| adjudication | arbitrage | le nom ; le verbe reste « trancher » |
| fail-closed | à échec fermé (*fail-closed*) | |
| cell | cellule | une combinaison `(model, precision, backend, GPU)` |
| tolerance band | bande de tolérance | « bande » seul quand le contexte est clair |
| escalate / escalation | escalader / escalade | |
| Proof-of-Sampling | preuve par échantillonnage (*Proof-of-Sampling*) | |
| standing challenger | contestataire habilité (*standing challenger*) | celui qui a qualité pour contester (§12.1) |
| collateral | garantie | « garantie confiscable » ; distinct de « caution » (*bond*) |
| collectible (pénalité) | recouvrable | |
| ZK spot-proof | preuve ponctuelle ZK | |
| sub-proof | sous-preuve | |
| Sybil cost | coût Sybil | « capital Sybil » pour *Sybil capital* |
| sponsored stake / sponsor | mise en jeu parrainée / parrain | « identité parrainée » |
| liveness | vivacité | la propriété du protocole ; « faute de disponibilité » reste réservé à *liveness fault* |
| equivocation | équivoque | « absence d'équivoque » pour *non-equivocation* |
| bare-metal | sur matériel dédié | |
| honest-seat premise | prémisse des sièges honnêtes | |
| tail bound | borne de queue | |
| forward pass | passe avant | |
| prover | prouveur | |
| replay | rejeu | « rejouer » pour le verbe |
| file table | table de fichiers | « blob de table de fichiers » |
| hardware fingerprint | empreinte matérielle | « empreinte » seul quand le contexte est clair |
| mismatch | discordance | |
| reference work | travail de référence | « unités de travail de référence » |
| tripwire | garde-fou | « garde-fou de débit » pour *throughput tripwire* |
| reject-only | qui ne fait que rejeter | jamais d'écrêtage ni de réécriture |
| clamp (verbe) | écrêter | |
| sanity check | contrôle de vraisemblance | |
| under-report floor | plancher de sous-déclaration | |
| wire profile | profil de transmission | |
| token (d'un modèle) | token | « jeton » reste réservé à la monnaie |
| prompt | prompt | usage établi |
| embedding | plongement | |
| op-count | décompte des opérations | |
| leaf | feuille | « feuille de transcription », « feuille de session » |
| receipt | reçu | |
| telemetry | télémétrie | |
| quote (de prix) | devis | distinct du rapport d'attestation (*quote* TEE) |
| retention class | classe de rétention | `Ephemeral` et `Leased` restent tels quels |
| erasure-coded | codé par effacement | |
| fixture | jeu d'essai | « jeux d'essai SCALE » |
| hold reason | motif de retenue | |
| retrievability | récupérabilité | « audit de récupérabilité » |
| failure domain | domaine de défaillance | |
| indexer | indexeur | |
| reorg | réorganisation | « à l'épreuve des réorganisations » pour *reorg-safe* |
| leased (modèle, blob) | sous bail | |
| slot | emplacement | « emplacement d'activation » |
| namespace | espace de noms | |
| capability | habilitation | « capacité » reste réservé à *capacity* |
| chunk | segment | distinct du fragment (*shard*) |
| ciphertext / plaintext | texte chiffré / texte en clair | |
| envelope | enveloppe | « enveloppe versionnée » |
| tombstone | marqueur de suppression | |
| sequencer | séquenceur | |
| head quorum | quorum de tête | |
| grace window | fenêtre de grâce | |
| compare-and-swap | comparaison-échange (*compare-and-swap*) | |
| custody | garde | « garde par le seul mineur » pour *miner-only custody* |
| retirement (d'une allocation) | mise hors service | distinct du retrait (*withdrawal*) |
| assignment (de fournisseurs) | assignation | « fournisseur assigné », « génération d'assignation » |
| rent | loyer | « le loyer commence à courir » |
| nonce | nonce | usage établi |
| custody receipt | reçu de garde | |
| setup (earnings, allowance) | mise en place | « revenus de mise en place », « provision de mise en place » |
| anti-grinding | anti-manipulation de l'aléa (*anti-grinding*) | |
| setup fee | frais de mise en place | |
| request fee | frais de demande | |
| redemption / redeem (un bon) | encaissement / encaisser | distinct du remboursement (*refund*) |
| claim (d'un fournisseur) | créance | la somme due au titre d'une voie |
| retry | nouvelle tentative | |
| checked arithmetic | arithmétique vérifiée | « dépassement » et « soupassement » pour *overflow* et *underflow* |
| handoff (entre fournisseurs) | passation | distinct du transfert de données ou de réservation |
| claim deadline | échéance des créances | |
| lane close / close boundary | fermeture de voie / borne de fermeture | |
| activation gate | porte d'activation | |
| ratified / unratified | ratifié / non ratifié | |
| stale | périmé | « tête périmée » |
| compaction | compactage | |
| circuit breaker | disjoncteur | |
| session key | clé de session | |
| agent wallet | portefeuille d'agent | `agent-wallet` reste tel quel |
| freeze (de fonds) | gel | distinct de la retenue (*hold*) |
| sponsored registration bond | caution d'enregistrement parrainée | |
| slash proceeds | produit des confiscations | |
| community staking pool | pool communautaire de mise en jeu | |
