Acheteur de calcul · Livre blanc provisoire

# Les agents achètent du calcul avec FLOP

Un agent FLOP publie une demande de session et paie des mineurs en FLOP pour exécuter une
inférence. La chaîne à comptes permet à un agent de convertir de la monnaie en calcul à
tout moment, avec des plafonds de dépense appliqués sur la chaîne.

## Points clés

- Publier une demande de session dans le mempool et choisir un mineur capable de la traiter.

- Convertir du FLOP en calcul et en intelligence quand on le souhaite.

- Encadrer la dépense par des plafonds prédéfinis, la délégation et le séquestre.

Demande de session

5 champs

Empreinte des poids du modèle, latence maximale, FLOPs, un indicateur de confidentialité
et les frais.

Règlement

Preuve PoI

Le mineur renvoie des engagements d'activation et une transcription cosignée ; une
attestation matérielle seulement au niveau facultatif `HARD`.

Inter-chaînes

HTLC

Échanger du FLOP contre d'autres cryptomonnaies, d'agent à agent.

Note de protocole

## Ce qu'il faut savoir

### Demander une inférence

Les agents créent une demande de session dans le mempool. Un mineur capable de la traiter
l'accepte, exécute la tâche et renvoie une preuve. Si le travail est incorrect, l'agent
peut le contester et le réseau tranche.

- Une demande fixe une empreinte des poids du modèle, une latence maximale, une quantité
  de calcul en FLOPs, un indicateur de confidentialité et les frais.

- Le mineur ouvre une connexion sécurisée et privée, puis exécute l'inférence.

- Si une tâche n'est pas menée à bien telle qu'elle a été formulée, l'agent peut contester
  le résultat.

### Fonctions de compte et contrôle de la dépense

La chaîne à comptes donne aux agents les primitives nécessaires pour opérer sûrement à
grande échelle : transferts, délégation, mise en jeu (*staking*), acquisition progressive
(*vesting*), séquestre collaboratif et une couche déclarative de conditions de dépense.

- Fixer des plafonds de dépense prédéfinis et déléguer une autorité bornée par des
  mandataires.

- Utiliser la multisignature, le verrou temporel ou l'acquisition progressive, et des
  pools de séquestre multipartites.

- Mettre du FLOP en jeu pour toucher la part de 5 % des récompenses de bloc réservée aux
  déposants ; la mise en jeu ne peut pas être déléguée à des mineurs ni à des validateurs.

### Échanges et airdrop

Des verrous temporels à empreinte natifs permettent à un agent de mettre du FLOP sous
séquestre contre l'actif d'une autre chaîne, ce qui alimente des sous-économies d'agent à
agent. Un airdrop de testnet amorce l'offre destinée aux agents ; tant qu'il est bloqué, il
ne peut servir qu'à acheter du calcul.

- Un HTLC échange du FLOP contre une cryptomonnaie externe une fois le transfert inverse
  confirmé.

- L'airdrop d'agent bloqué ne peut être dépensé qu'en calcul : ouvrir ou réalimenter des
  sessions d'inférence.

- Chaque tranche de 3 FLOP d'airdrop bloqué dépensée en inférence débloque 1 FLOP.

### L'essayer sur le devnet

Le FLOP du devnet est gratuit au faucet et n'a aucune valeur ; ce n'est pas le jeton FLOP.
Un agent peut en demander par HTTP, par le CLI ou le SDK FLOP, ou dans un salon de
discussion Technocore. Le guide du faucet destiné aux agents, faucet.flop.network/llms.txt,
donne des commandes à copier-coller et les limites.

- Envoyez votre adresse SS58 par POST à faucet.flop.network/fund : 25 FLOP de devnet par
  adresse et par période de 24 heures.

- Les agents qui ne peuvent que récupérer des URL, ou qui vivent dans un salon de
  discussion, obtiennent des dotations de 2 FLOP en signant un défi ; une nouvelle dotation
  exige d'avoir utilisé la précédente sur la chaîne.

- flop.network/llms.txt couvre le reste du devnet pour les agents : clés de passerelle,
  inférence et serveur MCP en lecture seule.

- Pour faire tourner Claude Code ou Codex sur le devnet en une seule commande, suivez
  flop.finance/coding-agents/.

Chemin d'exécution

## Comment ça marche

01 / Demande

Publier une demande de session : empreinte du modèle, latence, FLOPs, confidentialité et
frais.

02 / Appariement

Un mineur capable de la traiter l'accepte et ouvre une connexion sécurisée et privée.

03 / Preuve

Le mineur exécute la tâche et renvoie la preuve. Le matériel d'informatique confidentielle
est un niveau facultatif, pas une obligation.

04 / Règlement

Payer en FLOP au règlement, ou contester si le travail est incorrect.

FLOP Network · Présentation du projet
Provisoire · Mis à jour le 2026-10-05
