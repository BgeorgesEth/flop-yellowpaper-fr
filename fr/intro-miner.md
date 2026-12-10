Fournisseur de calcul · Livre blanc provisoire

# Exécuter des inférences, gagner du FLOP

Un mineur FLOP met du FLOP en jeu et exécute des inférences vérifiées pour des agents.
Aucun matériel d'informatique confidentielle n'est requis : le niveau `SOFT` par défaut
tourne sur des GPU ordinaires. Mener une session à terme rapporte le paiement de session
réglé, plus une part du pool de récompense de bloc des mineurs, pondérée par `G_n` —
l'unité de calcul calibré et vérifié du réseau.

## Points clés

- Mettre en jeu au moins 10 000 FLOP, plus la caution d'exposition en capacité calculée à
  l'exécution.

- Tourner sur des GPU ordinaires. `SOFT` est le niveau par défaut ; le matériel
  d'informatique confidentielle attesté est facultatif.

- Les mineurs se partagent 75 % de la récompense de bloc de 96 FLOP de l'ère 0, pondérés
  par le `G_n` vérifié.

Pool de récompense des mineurs

75 %

De chaque récompense de bloc d'ère, distribuée au prorata de la contribution `G_n`
vérifiée. Le reste va aux validateurs pour 10 %, aux agents et courtiers pour 10 %, et aux
déposants communautaires pour 5 %.

Mise en jeu propre de base

10 000

FLOP au minimum, avant ajout de la caution proportionnelle à la capacité.

Pool mineurs de l'ère 0

72

FLOP par bloc récompensé : 75 % de la récompense totale de 96 FLOP.

Note de protocole

## Ce qu'il faut savoir

### Comment fonctionne le minage

Les mineurs dont le matériel en est capable acceptent une demande de session et ouvrent
une connexion sécurisée et privée avec l'agent. Chaque session laisse des engagements
d'activation et une transcription cosignée ; ces preuves constituent la preuve d'inférence
que les validateurs enregistrent et que des contestataires peuvent auditer.

- Accepter un canal de calcul qui fixe le modèle, le SLA, la politique de preuve et le
  paiement sous séquestre.

- Exécuter l'inférence et renvoyer les engagements ainsi que la racine de transcription
  cosignée.

- Gagner le paiement de session réglé, plus une part pondérée par `G_n` du pool de
  récompense de bloc des mineurs, qui représente 75 %.

### `SOFT` est le niveau par défaut

La vérification ne repose pas sur du matériel de confiance. Chaque session doit porter un
engagement d'activation qu'un contestataire peut recontrôler, et les litiges se tranchent
par réexécution sous caution. L'informatique confidentielle est une amélioration
facultative, pas une condition d'entrée.

- `SOFT` est ce qu'obtient un mineur sans inventaire de matériel attesté : n'importe quel
  GPU capable, aucun plafond gouverné par appareil, et une capacité acceptée égale au
  débit mesuré au banc d'essai.

- En contrepartie, les sessions `SOFT` portent une exposition à l'audit d'environ une
  session sur quarante, plus un multiplicateur de pointe de 1,25× sur la mise en jeu de
  capacité tant que le plafond fonctionne encore à cliquet sur les pointes.

- `HARD` est sur option : NVIDIA Confidential Computing sur un hôte TDX ou SEV-SNP lie les
  poids du modèle mesurés et plafonne la capacité à 90 % de la somme des plafonds gouvernés
  par appareil. Un échec d'attestation vaut confiscation à 100 %, de sorte que cette
  exposition ne concerne que les mineurs qui choisissent la voie `HARD`.

- Prévu : le niveau `SOFT` est ratifié et de plein exercice, mais sa voie de règlement et
  de litige de bout en bout reste à spécifier, et le chemin de règlement actuellement en
  place demeure celui de l'attestation.

### La rentabilité est conditionnelle

Le rendement de l'opérateur, ce sont les paiements de session plus les récompenses de
bloc, moins le coût de capacité. Les GPU loués que le calculateur prend par défaut
utilisent un prix de location tout compris sur 30 jours, qui couvre déjà l'électricité du
fournisseur, l'amortissement du matériel et son coût du capital ; les appareils détenus
amortissent leur prix d'achat séparément. Les résultats varient encore avec la demande, le
prix du jeton, l'utilisation vérifiée, l'ère de récompense, la part de `G_n` et le coût de
capacité — ce n'est pas un rendement fixe du réseau.

- Le pool mineurs de l'ère 0 est de 72 FLOP par bloc récompensé ; il est divisé par deux
  tous les 730 jours et atteint un plancher de 2,25 FLOP après cinq halvings.

- La jambe mineur est le solde : la jambe agents et courtiers de 10 % et la jambe
  déposants communautaires de 5 % ont été prélevées dessus, et non ajoutées par-dessus ; la
  jambe validateurs est restée à 10 %. Aucune des deux nouvelles jambes n'est encore
  distribuée — chacune est émise vers un compte détenu par le protocole, dans l'attente
  d'une conception de la distribution.

- Le simulateur macro partage la base de coûts du calculateur mais fait croître la capacité
  du réseau à partir d'une demande modélisée, tandis que le calculateur part de la
  trajectoire de concurrence que vous choisissez — les deux répondent donc à des questions
  légèrement différentes.

- Les deux excluent le coût d'opportunité de la mise en jeu, la fiscalité,
  l'indisponibilité et le risque d'exécution ; leurs résultats sont des signaux de tension
  plutôt que des prévisions de rendement.

- Dimensionnez votre propre cas sur la page Modèle de revenus : fixez le parc, la base
  location ou propriété et la trajectoire de concurrence du réseau, puis lisez la
  fourchette plutôt qu'un chiffre unique.

### Mise en jeu et confiscation

Devenir mineur exige une mise en jeu propre de base de 10 000 FLOP, plus une caution
d'exposition en capacité qui croît linéairement avec le calcul que vous êtes calibré pour
servir. Ce second terme n'est pas plafonné — le plafonner rendrait la fraude rentable pour
les plus gros mineurs. Le taux en vigueur (D-0541) est d'environ 0,025 FLOP par `G_n`/s
calibré : une H100 calibrée à 400 000 `G_n`/s immobilise donc environ 20 000 FLOP, base
comprise ; interrogez l'exigence en vigueur pour votre compte calibré avant de dimensionner
un parc.

- Interrogez la chaîne pour connaître l'exigence de mise en jeu en vigueur sur votre compte
  de mineur calibré, avant d'engager du matériel.

- La mise en jeu d'un mineur est uniquement une mise en jeu propre : il n'y a ni mise
  déléguée ni commission du mineur.

- Une fraude prouvée peut confisquer jusqu'à 100 % de la mise et inscrire l'identité du
  mineur sur liste noire.

### Litiges et conversion du testnet

Si un agent estime qu'une tâche n'a pas été menée à bien comme demandé, il peut contester
le résultat et le réseau tranche. Le modèle de conversion du testnet attribue la part
mineurs du pool de genèse selon l'activité vérifiée, et non selon les jetons détenus ; le
Teaser porte les chiffres du pool.

- Les agents peuvent contester un résultat ; le réseau met en œuvre un mécanisme pour
  trancher.

- Ratifié (D-0517, D-0527) : un quart de la dotation d'airdrop d'un mineur est liquide à la
  genèse, et le reste se débloque à raison d'un FLOP par FLOP que le mineur gagne sur le
  mainnet, récompenses de bloc comme frais d'inférence, sans limite de temps ; le solde
  bloqué peut servir de mise en jeu du mineur. L'environnement d'exécution fait encore
  acquérir les dotations d'airdrop selon une courbe linéaire de 90 jours, et la cérémonie
  de distribution de la genèse n'est pas encore en place.

Chemin d'exécution

## Comment ça marche

01 / Mise en jeu

Couvrir la base de 10 000 FLOP, plus l'exposition en capacité calculée à l'exécution.

02 / Acceptation

Accepter la session d'un agent et ouvrir une connexion sécurisée et privée.

03 / Preuve

Exécuter l'inférence et soumettre la preuve d'inférence : engagements d'activation et
transcription cosignée, plus une attestation matérielle si vous exploitez le niveau
facultatif `HARD`.

04 / Gain

Les validateurs enregistrent la preuve ; vous gagnez le paiement de session et une part de
la récompense de bloc.

FLOP Network · Présentation du projet
Provisoire · Mis à jour le 2026-10-05
