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

Preuve PoUI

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

- Déléguer sa mise en jeu à des mineurs ou à des validateurs pour toucher une part des
  récompenses.

### Échanges et airdrop

Des verrous temporels à empreinte natifs permettent à un agent de mettre du FLOP sous
séquestre contre l'actif d'une autre chaîne, ce qui alimente des sous-économies d'agent à
agent. Un airdrop de testnet amorce l'offre destinée aux agents, débloquée par un usage
réel.

- Un HTLC échange du FLOP contre une cryptomonnaie externe une fois le transfert inverse
  confirmé.

- Les airdrops d'agent sont conditionnés à la dépense d'inférence ou à la délégation de
  mise en jeu.

- Chaque tranche de 3 FLOP de frais d'inférence débloque 1 FLOP d'airdrop.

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
Provisoire · Mis à jour le 2026-08-27
