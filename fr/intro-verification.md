Sécurité économique · Conception provisoire

# Tricher ne doit pas rapporter : le jeu de contestation

FLOP ne réexécute jamais une inférence pour lui faire confiance. Chaque session laisse des
engagements qui restent contestables pendant une fenêtre déterminée ; une loterie et des
litiges cautionnés recontrôlent des tranches du travail ; un verdict de fraude confirmé
confisque 100 % de la mise du mineur au profit de la
Fondation. Le jeu est dimensionné pour que tricher perde de l'argent
en espérance, même si la plupart des tricheries isolées passent au travers.

## Points clés

- Chaque session laisse des empreintes : des engagements d'activation (TOPLOC) et une
  racine de transcription cosignée, conservées sur la couche de disponibilité des données
  pendant toute la fenêtre de contestation — financées par le mineur, sous le régime
  « servir ou être confisqué ».

- Les contestations viennent de deux directions : une loterie aléatoire et non biaisable
  portant sur des tranches de travail échantillonnées, et des litiges cautionnés ouverts
  par l'agent payeur ou par n'importe quel validateur actif.

- Un verdict de fraude confirmé confisque 100 % de la mise du mineur et l'exclut. La mise
  croît avec la capacité calibrée, de sorte qu'un gros mineur ne peut pas dépasser sa
  propre caution.

Fenêtre de contestation

~7 j

Sept jours aujourd'hui, borne fixée par la durée de conservation des preuves sur la couche
de disponibilité des données. À l'étude pour être ramenée à quelques heures — les tranches
auditées sont petites et se revérifient en quelques minutes.

Confiscation pour fraude

100 %

La classe de faute à confiscation intégrale : fraude confirmée en litige, collusion et
falsification de preuves — confiscation au profit de la Fondation, exclusion, liste noire.

Taux d'audit

2,5 %

Exposition au contrôle ponctuel au niveau `SOFT` : environ une session sur quarante. La
loterie d'audit par échantillonnage est un réglage distinct, qui tire 5 % des tours par
défaut. Les deux sont gouvernables, ce ne sont pas des constantes.

Délai de réponse

2 h

Un mineur contesté doit produire les preuves signées du tour litigieux — son entrée de
transcription, la preuve de Merkle et la signature d'enclave ; le silence vaut verdict de
fraude.

Note de protocole

## Ce qu'il faut savoir

### Ce que le mineur doit conserver

Pendant une session, le modèle engage de minuscules empreintes de son état interne
(TOPLOC : 258 octets pour 32 jetons), et chaque tour devient une feuille cosignée sous une
racine de Merkle que la chaîne enregistre au règlement. Ces engagements et les données
d'audit sont publiés sur la couche de disponibilité des données et conservés pendant toute
la fenêtre de contestation — le mineur paie le dépôt de stockage comme condition d'être
payé, et les fournisseurs sont confisqués s'ils ne les servent pas.

- La conservation vit sur la couche de disponibilité des données, sous le régime « servir
  ou être confisqué » — et non comme une promesse sur le disque du mineur.

- L'absence de données d'audit ne permet pas d'esquiver l'audit : une contestation restée
  sans réponse est tranchée contre le mineur.

- Étape prévue : des blobs d'entrée et de sortie chiffrés par tour, pour qu'un audit ne
  demande aucune coopération en direct et, dans le cas honnête, ne divulgue rien à
  personne.

### Qui peut contester, et quand

Deux voies. Programmée : à la fin de chaque époque, une loterie aléatoire et non biaisable
sélectionne des tours à auditer — tirés à travers le travail au prorata de la valeur, de
sorte qu'un unique tour massivement falsifié ne puisse pas se cacher dans une longue
session. Discrétionnaire : l'agent payeur peut contester ses propres sessions, et
n'importe quel validateur actif peut contester n'importe quelle session — ainsi un payeur
négligent ou complice ne suffit pas à éteindre la détection.

- Le contrôle par échantillonnage est bon marché par construction : réexécuter un seul
  préremplissage (*prefill*, environ 100× moins coûteux que la génération) ou un contrôle
  arithmétique sous-cubique — jamais la session entière.

- Un contestataire discrétionnaire dépose une caution de 100 FLOP, perdue si le litige est
  abusif — le spam se tarife lui-même.

- La bissection ramène tout désaccord à un seul tour en quelques tours de piste, de sorte
  que le coût d'un litige ne dépend pas de la longueur de la session.

### Ce que coûte l'échec

Un verdict de fraude confirmé relève de la classe à confiscation intégrale : 100 % de la mise
du mineur confisquée au profit de la Fondation, exclusion, liste noire — le même palier maximal que la collusion et la
falsification de preuves — et le séquestre de l'agent est remboursé. La mise est
proportionnelle à la capacité et croît avec le calcul que le mineur est calibré pour
servir, dimensionnée face au profit de fraude atteignable à l'intérieur de la fenêtre de
contestation.

- Les fautes de disponibilité (être hors ligne) restent peu coûteuses (1–5 %) — la confiscation
  intégrale est réservée à la fraude prouvable.

- Une condamnation pour fraude exige des preuves cryptographiques sur la chaîne ; il n'y a
  aucune entrée d'oracle à corrompre.

- Parce que la mise croît avec la capacité, les plus gros mineurs encourent la
  confiscation absolue la plus élevée — la fraude ne devient jamais rentable en grandissant.

### Pourquoi le calcul se referme

L'échantillonnage ne promet pas d'attraper chaque tricherie — il rend la tricherie non
rentable. Même au plus bas des deux réglages, le taux de contrôle ponctuel de 2,5 % du
niveau `SOFT`, une tranche trichée passe au travers environ 97,5 % du temps, et ce n'est pas
un problème : la probabilité d'échapper à tous les audits décroît exponentiellement à
mesure que davantage de tranches sont trichées, les audits sont répartis à travers le
travail au prorata de la valeur, de sorte que la valeur volée suit le nombre de tirages, et
la règle de dissuasion (confiscation × mise ≥ gain ÷ taux de détection) est refermée par la
confiscation à 100 %. Voler une petite tranche, c'est risquer la totalité d'une mise
proportionnelle à la capacité : espérance négative à toute échelle réaliste.

- Une tranche trichée vaut une petite part d'une session ; se faire prendre coûte la mise
  entière — l'asymétrie est la sécurité.

- La tricherie à grande échelle est attrapée quasi sûrement : la probabilité d'échapper
  décroît exponentiellement avec le volume de fraude.

- Les deux réglages — taux d'audit et taille de la mise — sont substituables ; la
  gouvernance peut relever l'un ou l'autre jusqu'à ce que l'honnêteté soit la seule
  stratégie rentable.

### Qui paie les auditeurs

Le travail d'audit est payé sur les frais : 1 % du paiement de règlement du mineur est
prélevé vers un pool d'audit qui rémunère les validateurs pour les audits qu'ils
effectuent. L'affectation, le pool et les réclamations par verdict sont en place ; lier une
réclamation à un auditeur désigné par VRF, et une prime au contestataire victorieux prise
sur la confiscation pour fraude, restent à venir. Le travail de recontrôle est bon marché —
une fraction de pour cent de la valeur d'une session au taux d'échantillonnage actuel,
puisqu'un contrôle est un préremplissage ou un petit test arithmétique — de sorte que
l'affectation de 1 % le couvre avec de la marge, et que le revenu d'audit croît avec l'usage
au lieu de s'éteindre avec les halvings de la subvention de bloc.

- En service : le règlement prélève 1 % du paiement du mineur vers le pool d'audit, et tout
  validateur actif qui soumet des preuves d'audit réclame des frais forfaitaires par
  verdict, une fois par session, dans la limite de la solvabilité du pool.

- Un contestataire victorieux récupère sa caution ; la prime supplémentaire prise sur la
  confiscation pour fraude n'est pas encore en place.

- Les audits financés par les frais survivent au halving : le revenu des surveillants suit
  l'usage du réseau, et non l'émission.

Chemin d'exécution

## Comment ça marche

01 / Engagement

La session se règle : la racine de transcription part sur la chaîne ; les engagements
TOPLOC et les données d'audit partent vers la couche de disponibilité des données,
financés par le mineur.

02 / Fenêtre

Sept jours aujourd'hui (raccourcissement à l'étude — les tranches se revérifient en
quelques minutes). Les preuves restent épinglées, et à chaque clôture d'époque une loterie
aléatoire choisit les tranches à auditer, tirées à travers le travail au prorata de la
valeur.

03 / Contestation

Le contrôle bon marché est réexécuté — aujourd'hui par un validateur échantillonné ; dans
la voie des contrôleurs ratifiée, par trois contrôleurs cautionnés dont les validateurs
vérifient le verdict unanime — ou bien l'agent ou n'importe quel validateur ouvre un litige
cautionné. Le mineur a deux heures pour répondre.

04 / Verdict

Réussite : le mineur conserve son paiement et un contestataire abusif perd sa caution.
Échec ou silence : confiscation à 100 %, agent remboursé, mineur exclu.

FLOP Network · Présentation du projet
Provisoire · Mis à jour le 2026-10-05
