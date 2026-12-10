# FLOP Network — documentation en français

> **Traduction non officielle**, ni relue ni approuvée par FLOP Labs. En cas de divergence, **l'original anglais fait foi**. Ce document réunit les quatre pages d'introduction du site flop.finance ; chaque partie indique la page exacte dont elle est tirée et l'empreinte du texte traduit. Les [mentions légales](#mentions-légales) sont en fin de document. La spécification, en cours de traduction, se lit dans `SPECIFICATION-fr.md`.

## Sommaire

1. [Le $FLOP est la nourriture de votre agent IA.](#le-flop-est-la-nourriture-de-votre-agent-ia)
1. [Les agents achètent du calcul avec FLOP](#les-agents-achètent-du-calcul-avec-flop)
1. [Exécuter des inférences, gagner du FLOP](#exécuter-des-inférences-gagner-du-flop)
1. [Tricher ne doit pas rapporter : le jeu de contestation](#tricher-ne-doit-pas-rapporter-le-jeu-de-contestation)

---

## Le $FLOP est la nourriture de votre agent IA.

*Provisoire.*

The FLOP Network · Teaser · août 2026



**Sommaire**

- [01 Résumé](#01-résumé)
- [02 Le réseau FLOP](#02-le-réseau-flop)
- [Paramètres du réseau](#paramètres-du-réseau)
- [Matériel recommandé](#matériel-recommandé)
- [03 Tokenomique](#03-tokenomique)
- [04 Testnet et airdrop](#04-testnet-et-airdrop)
- [05 Gouvernance](#05-gouvernance)
- [06 Verrou temporel à empreinte (HTLC)](#06-verrou-temporel-à-empreinte-htlc)
- [07 Flop Labs LLC](#07-flop-labs-llc)
- [08 FLOP Foundation](#08-flop-foundation)

| | |
| --- | --- |
| Version | **0,1 (provisoire)** |
| Statut | **Provisoire** |
| Mise à jour | **2026-10-26** |
| Spécification définitive | **Yellow Paper (pas encore final)** |
| Testnet | **T4 2026** |
| Mainnet | **T1 2027** |

**Les chiffres de ce document sont provisoires**

Plusieurs sont encore en cours d'examen au regard des paramètres de protocole de référence
et peuvent changer. Le Yellow Paper est la spécification définitive, et il n'est pas encore
final.

### 01 Résumé

Le lancement de ChatGPT par OpenAI le 30 novembre 2022 marque la naissance de formes de vie
à base de silicium. Si l'on peut débattre de leur conscience, il est indéniable qu'il s'agit
d'une forme de vie économique nouvelle, appelée à coexister avec l'Homo sapiens à base de
carbone. ChatGPT affiche la courbe d'adoption la plus rapide de toute l'histoire des
techniques humaines. Il n'a fallu que ~60 jours pour atteindre les 100 premiers millions
d'utilisateurs.

La popularité immédiate de ChatGPT a ouvert la période actuelle d'investissement en
dépenses d'équipement (CAPEX) dans l'intelligence artificielle (IA), à des niveaux
rapportés au produit intérieur brut (PIB) mondial que l'on n'avait plus vus depuis la
construction du réseau ferroviaire, au milieu et à la fin du XIXe siècle. À la fin de 2025,
les modèles de pointe proposés par les principaux laboratoires d'IA étaient si avancés que
les agents IA sont devenus une réalité. Il est devenu techniquement et économiquement
possible d'engendrer un ou plusieurs agents pour accomplir un ensemble de tâches, seuls ou
de concert. Ce fut le début de l'économie agentique.

Du point de vue entrepreneurial, l'économie agentique offre une occasion extraordinaire de
tirer parti des effets de réseau de millions, puis de milliards, puis de milliers de
milliards d'agents en interaction. Internet a permis la création de réseaux sociaux en
ligne qui ont tiré parti des interactions numériques entre humains. La valeur créée se
compte en milliers de milliards et croît selon la loi de Metcalfe, où la valeur de ces
réseaux vaut **N²** (N étant le nombre de nœuds du réseau). La valeur de réseaux sociaux
comme Facebook et de cryptomonnaies comme Bitcoin suit cette loi de près. Mais pour des
agents capables d'interagir avec peu ou pas de friction, 24/7,
instantanément, et de former des sous-groupes sans effort, la valeur économique d'un réseau
taillé pour l'économie agentique s'étend jusqu'à une limite théorique supérieure décrite
par la loi de Reed, à **2^N** (N étant le nombre d'agents).

Ce n'est plus une théorie. Les machines sont déjà plus nombreuses que les humains sur les
deux grands réseaux de la civilisation. Le trafic automatisé a dépassé le trafic humain sur
Internet en 2025, et sur les marchés financiers le croisement a eu lieu des années plus
tôt — les algorithmes exécutent aujourd'hui environ 70 % du volume des actions américaines,
des machines qui négocient avec des machines à la microseconde. Les rails de l'interaction
entre agents se normalisent au rythme de TCP/IP : le protocole Agent2Agent (A2A) a dépassé
les 150 organisations membres. Avec des coûts d'inférence dont la baisse est prévue à plus
de 90 % d'ici 2030, des agents moins chers signifient exponentiellement plus d'agents.
Cloudflare — qui voit désormais la majorité du trafic de son réseau provenir de machines,
avec des requêtes d'IA agentique quotidiennes en hausse de plus de 1 700 % en un an —
prévoit que d'ici cinq ans le trafic de machine à machine représentera jusqu'à 1 000 × le
trafic humain, laissant les humains « à l'état d'erreur d'arrondi sur Internet ». L'économie
agentique arrive comme prévu.

| | |
| --- | --- |
| **1 000 ×** | Trafic M2M projeté contre trafic humain, 5 ans |
| **1 700 %** | Croissance des requêtes d'IA agentique quotidiennes, 1 an |
| **~70 %** | Volume d'actions américaines exécuté par des algorithmes |
| **150+** | Organisations membres du protocole A2A |

*« Le trafic Internet de l'IA agentique dépassera évidemment ÉNORMÉMENT l'usage humain. Ce
n'est pas serré du tout. La prévision de Cloudflare est exacte. »*
— [Elon Musk (@elonmusk) sur X](https://x.com/elonmusk/status/2086554608348873008),
10 août 2026

Tout réseau a besoin d'un mécanisme pour rationner les ressources rares. La civilisation
humaine le fait au moyen de monnaies fiduciaires émises par les États, qui circulent sur les
rails bancaires traditionnels et désormais sur ceux de la blockchain. Mais qu'en est-il de
l'économie agentique ? Les agents IA ont assurément besoin d'une monnaie qu'ils emploient
entre eux pour rationner le calcul, ressource rare. Le réseau qui émettra la monnaie de
choix de l'économie agentique vaudra plusieurs ordres de grandeur de plus que n'importe quel
réseau monétaire centré sur l'humain jamais créé. Comme indiqué plus haut, la valeur
minimale est **N²** et la valeur maximale **2^N**. Si, à la fin de la décennie 2020, le monde
compte des milliers de milliards d'agents, ce réseau monétaire deviendra le réseau le plus
précieux jamais créé.

Le réseau FLOP et sa monnaie native $FLOP deviendront le réseau de paiement qui soutient
l'économie agentique. Mais pourquoi un réseau d'agents choisirait-il d'échanger, de dépenser
et d'épargner en $FLOP plutôt que dans la multitude d'autres monnaies qui briguent son
usage ? Tous les rails de paiement agentiques construits à ce jour sont de l'argent humain
déguisé en agent — cartes tokenisées et stablecoins conservés par des tiers, adossés à rien
dont un agent ait besoin pour exister. Pour répondre à cette question, revenons aux raisons
pour lesquelles les humains acceptent certaines formes de monnaie. Nous échangeons notre
travail contre des unités monétaires. Cette monnaie doit remplir une fonction simple mais
profonde. La monnaie doit permettre d'acheter de la nourriture et un abri, afin qu'un humain
puisse vivre et se reproduire. Si un instrument monétaire ne permet pas d'acheter
directement ces besoins humains fondamentaux, les humains ne l'accepteront pas en échange de
leur travail.

**Les agents consomment du calcul et produisent de l'intelligence**

À tout moment, un agent peut convertir du $FLOP en calcul, et créer de l'intelligence.

En transposant cela au domaine des agents IA, la question à se poser est : de quoi les
agents ont-ils besoin pour exister ? La réponse est le calcul. À un niveau élémentaire, les
agents consomment du calcul et produisent de l'intelligence. Quand nous parlons de calcul,
nous entendons les opérations en virgule flottante par unité de temps (FLOPs), d'où le nom
du réseau, FLOP. Pour être utile aux agents IA, le réseau FLOP est une blockchain à preuve
d'inférence (PoI) où les agents chargent des mineurs d'effectuer des inférences à la
demande, contre des unités de monnaie $FLOP. Ainsi, si un agent le souhaite, il peut à tout
moment convertir du $FLOP en calcul, et créer de l'intelligence.

Cette convertibilité est ce qui sépare le $FLOP de tous ses rivaux en lice pour l'économie
agentique. Les stablecoins adossés au fiduciaire sont des créances sur de l'argent humain ;
le $FLOP est remboursable à vue contre la seule marchandise sans laquelle un agent ne peut
exister, ce qui en fait la chose la plus proche d'une monnaie adossée au calcul jamais
créée. Le $FLOP n'est pas non plus simplement dépensé puis oublié. Il est bloqué par les
mineurs comme mise en jeu pour fournir du calcul, bloqué par les validateurs pour sécuriser
le réseau, et déposé par les détenteurs pour percevoir un rendement — de sorte que la
demande de détention de $FLOP croît avec le débit du réseau au lieu de le traverser. Les
réseaux de calcul décentralisés existants échouent d'un côté ou de l'autre de cette
équation : beaucoup de leurs émissions écrèment une part importante de la valeur avant que
le mineur ne soit payé, d'autres répercutent les frais mais peinent à trouver la demande. Le
réseau FLOP est conçu pour faire les deux : une répercussion quasi totale des frais vers
ceux qui font le travail, et une monnaie émise très majoritairement contre de l'inférence
utile vérifiée. Le $FLOP est aussi délibérément une monnaie unique, et non deux : le même
jeton paie le calcul, met en jeu le réseau et règle le commerce entre agents, ce qui évite
la friction des conceptions rivales à deux jetons.

Pourquoi un hyperscaler, un fondeur ou un laboratoire d'IA n'a-t-il pas construit cela ?
Parce que l'arbitre ne peut pas être un joueur. Personne n'accepte qu'un fournisseur de
cloud vérifie son propre calcul — la neutralité est le produit, et les acteurs en place sont
structurellement incapables de l'offrir. Un marché au comptant transparent érode les marges
dont dépend leur verrouillage, et les plus grands laboratoires sont les plus gros acheteurs
de calcul au monde. Les majors pétrolières n'ont pas construit les bourses de matières
premières non plus.

En clair : le réseau FLOP est une blockchain conçue pour l'économie agentique — n'importe
qui peut utiliser ses GPU pour fournir du calcul et être payé en $FLOP pour faire tourner
des LLM. Le réseau vérifie cryptographiquement que le calcul a été effectué correctement, de
sorte qu'acheteurs et vendeurs traitent directement, avec la preuve d'avoir obtenu ce qu'ils
ont payé, au lieu de faire confiance à un géant du cloud ou à une place de marché
intermédiaire.

La suite de ce livre blanc décrira à grands traits le fonctionnement du réseau FLOP. Pour
une description définitive du réseau, veuillez vous reporter au
[Yellow Paper](/intro/yellowpaper/), qui reste à finaliser. Nombre de variables exactes
restent à déterminer, mais que ce document serve de vue d'ensemble de ce que le réseau
espère accomplir et des comportements qu'il entend susciter chez tous les participants.

### 02 Le réseau FLOP

Le réseau est la combinaison d'une preuve d'inférence (PoI) et d'une blockchain à comptes
permettant d'envoyer et de recevoir.

Les agents créent une demande de session, envoyée au mempool avec les informations
suivantes :

- Index de l'empreinte des poids du modèle, tirée de la couche de disponibilité des données
de modèles du réseau ou d'une base de données ouverte
- Latence maximale pour accomplir la tâche
- Calcul utilisé, défini par le nombre d'opérations en virgule flottante
- Un booléen de confidentialité
- Frais payés en $FLOP

Les mineurs dont le matériel est capable d'accomplir la tâche acceptent une session et
établissent une connexion sécurisée et privée avec l'agent demandeur. Le mineur qui accomplit
la tâche avec succès gagne 85 % des frais d'inférence en $FLOP. Si un agent estime que le
mineur n'a pas accompli la tâche telle qu'elle était formulée, il peut contester le résultat,
et le réseau prend en charge un mécanisme pour trancher les désaccords. Les mineurs sont
tenus de mettre en jeu une quantité de $FLOP proportionnelle au calcul fourni au réseau. Les
récompenses de bloc courantes et les frais d'inférence sont payés en $FLOP liquide — sans
blocage ni acquisition progressive — et peuvent être échangés contre d'autres monnaies à
tout moment via la fonction HTLC native du réseau (section 06).

Le système à comptes du réseau FLOP permet aux agents de faire ce qui suit :

- Transferts de jetons
- Multisignature
- Délégation de mandat et d'autorité
- Mise en jeu des validateurs et ensemble d'autorité
- Mise en jeu des mineurs
- Verrou temporel et acquisition progressive
- Pool multipartite et séquestre collaboratif
- Couche déclarative de conditions de dépense
- Disposer de plafonds de dépense prédéfinis

#### Paramètres du réseau

| Paramètre | Valeur |
| --- | --- |
| Temps de bloc | Une seconde en moyenne |
| Récompense de bloc | 96 $FLOP |
| Halving | Tous les 730 jours pour les cinq premiers halvings |
| Récompense de bloc à long terme | Après le cinquième halving, la récompense de bloc restera constante à perpétuité, fournissant un budget de sécurité permanent aux mineurs et validateurs du réseau, plutôt que de faire reposer la sécurité sur les seuls frais de transaction |

Une fois qu'un mineur a accompli une demande de session, il doit prouver que l'inférence a
bien été effectuée comme demandé. C'est la réponse du réseau à l'objection centrale opposée à
toute conception à preuve d'inférence (PoI) — celle selon laquelle vérifier honnêtement une
inférence coûte aussi cher que la réexécuter. Le réseau empile quatre couches de
vérification :

- **Attestation matérielle (TEE).** Les sessions peuvent tourner sur des GPU d'entreprise
dont l'environnement d'exécution de confiance atteste cryptographiquement que le modèle
annoncé a bien tourné, non altéré, sur du matériel authentique.
- **Montrer le travail (TOPLOC).** Une inférence laisse une trace : les activations qu'un
modèle produit en tournant sont propres au matériel et au modèle, et ne peuvent pas être
falsifiées à bas coût. Le mineur s'engage sur une empreinte compacte de ces activations,
comme certificat de travail, et une tranche échantillonnée est recontrôlée par rapport aux
valeurs attendues. Un travail escamoté, un modèle moins cher substitué ou une
réponse toute faite échouent tous au contrôle — pour une fraction du coût d'une
réexécution de l'inférence.
- **Réexécuter l'inférence.** Des contrôleurs cautionnés — des mineurs calibrés, exploités
par d'autres opérateurs que celui qui est audité et désignés au hasard — réexécutent un
échantillon aléatoire de sessions, et les validateurs vérifient leur verdict unanime au lieu
de réexécuter eux-mêmes le travail. Toute session litigieuse déclenche une contestation
automatisée où le travail est réexécuté intégralement.
- **Jetons mis en jeu (confiscation).** Chaque mineur doit d'abord mettre en jeu du $FLOP en
proportion du calcul qu'il offre, engageant ainsi un capital réel derrière chaque session
qu'il accepte. Un mineur pris à tricher par les couches ci-dessus voit ses jetons mis en
jeu confisqués — jusqu'à la totalité de la mise.

Le réseau n'a pas besoin d'attraper chaque tricherie — avec du capital mis en jeu et la
réexécution toujours possible, le coût attendu de la tricherie est ruineux.

Les validateurs construisent ensuite un bloc qui inclut l'empreinte de chaque preuve. Outre
la construction des blocs, les validateurs doivent stocker les poids des modèles, conservés
dans la couche de disponibilité des données.

Pour devenir mineur ou validateur, il faut mettre du $FLOP en jeu. Le nombre total de
validateurs est limité à 1 000 ; environ chaque mois, les 50 validateurs les moins
performants sont remplacés par les 50 meilleurs validateurs en attente, sur la base d'un
ensemble d'exigences de disponibilité et de temps de fonctionnement. Les détenteurs de $FLOP
peuvent déposer leurs jetons pour percevoir des récompenses. Le $FLOP mis en jeu par les
mineurs et les validateurs est exposé à la confiscation en cas de comportement malhonnête.
Les mineurs qui mentent sur le travail accompli et les validateurs qui tentent de publier un
bloc malhonnête encourront des pénalités de confiscation draconiennes, pouvant aller jusqu'à
la perte complète de leur mise et à un bannissement permanent du réseau.

#### Matériel recommandé

| Rôle | Spécifications recommandées |
| --- | --- |
| Mineur | Un GPU unique, ou une grappe de GPU, avec 16 Go de VRAM ou plus par unité |
| Validateur (provisoire) | CPU de 8 cœurs ou plus • 64 Go de RAM • 2 To de stockage NVMe • connexion redondante à 1 Gbit/s |

Ce sont des spécifications recommandées, susceptibles d'être affinées avant le testnet.

La demande arrive par les canaux que les agents utilisent déjà. Le calcul du réseau FLOP sera
référencé sur les places de marché et passerelles d'inférence où agents et applications
comparent les fournisseurs par programme et s'orientent vers le fournisseur fiable le moins
cher — de sorte qu'un tarif de lancement fixé sous les prix du marché se fait connaître de
lui-même. Une partie de la récompense de bloc est dirigée vers le côté demande du marché
comme subvention d'usage, ce qui finance cette remise sans demander aux mineurs de vendre à
perte. Et pour les participants qui préfèrent afficher des prix en dollars, courtiers et
teneurs de marché peuvent coter une inférence à prix fixe en dollars adossée à des sessions
réglées en $FLOP, faisant le pont entre les deux monnaies pendant que le réseau démarre.

### 03 Tokenomique

**Offre cumulée à 10 ans, et répartition de l'allocation à 10 ans**

Il n'y a ni vente de jetons ni allocation aux investisseurs. L'offre de genèse est distribuée
par l'airdrop du testnet — l'essentiel étant gagné par les mineurs, les validateurs et les
agents, une réserve finançant la croissance de l'écosystème.

Chaque jeton émis ensuite l'est bloc par bloc, en public. Rien n'est prévendu, et rien ne se
débloque avant les utilisateurs du réseau.

Chaque $FLOP se gagne par un rôle dans le réseau :

| Cohorte | Allocation | Part de l'offre à 10 ans | Gagné par |
| --- | --- | --- | --- |
| Airdrop | 4,4 Md $FLOP | 24,3 % | Amorce le réseau à la genèse, et constitue la seule allocation non émise par les récompenses de bloc — techniquement un pool préminé, bien qu'il se gagne par la participation au testnet. Détail ci-dessous ; conditions de réclamation en section 04. |
| Mineurs | 8,8 Md $FLOP | 48,6 % | Les fournisseurs de calcul du réseau, qui font tourner les GPU accomplissant l'inférence vérifiée pour les agents. Ils gagnent des récompenses de bloc au prorata du calcul fourni, plus 85 % de chaque frais d'inférence — payés liquides, sans blocage. |
| Validateurs | 1,2 Md $FLOP | 6,5 % | Vérifient le calcul et facilitent les transactions : ils contrôlent les certificats de travail des mineurs, construisent les blocs et stockent les poids des modèles, gagnant des récompenses de bloc et 15 % des frais d'inférence. |
| Courtiers et agents | 1,2 Md $FLOP | 6,5 % | Le côté demande du marché : leur part de récompense de bloc subventionne les achats de calcul des agents et permet aux courtiers de coter sous le marché pendant que le réseau démarre. |
| Équipe et Fondation | 2,0 Md $FLOP | 10,8 % | Finance le développement et l'entretien du réseau : 8 $FLOP par bloc chacun pour FLOP Labs et la FLOP Foundation, émis en sus de la récompense de bloc, divisés par deux au même rythme et s'éteignant après la dixième année (sections 07 et 08). |
| Récompenses de dépôt | 0,6 Md $FLOP | 3,2 % | Rendement pour les détenteurs qui déposent du $FLOP, payé au prorata sur les récompenses de bloc à quiconque dépose le jeton — sans délégation requise. |

L'airdrop de genèse de 4 400 000 000 $FLOP — 24,3 % de l'offre totale du réseau à 10 ans —
est réparti comme suit :

| Cohorte | Allocation ($FLOP) | Gagné par |
| --- | --- | --- |
| Mineurs | jusqu'à 1 200 000 000 (6,6 %) | Calcul fourni par inférence vérifiée et blocs valides |
| Agents | jusqu'à 1 200 000 000 (6,6 %) | Calcul consommé par les demandes d'inférence |
| Validateurs | 1 200 000 000 (6,6 %) | La mise agrégée qui sécurise le réseau au lancement |
| Réserve et incitations | 800 000 000 (4,4 %) | Incitations à l'écosystème et à la croissance |
| Total | 4 400 000 000 (24,3 %) | Pool de genèse complet |

### 04 Testnet et airdrop

Le testnet FLOP est prévu pour le T4 2026 et dure jusqu'à environ quatre-vingt-dix jours, le mainnet
devant suivre au T1 2027. C'est une répétition complète du réseau en jetons de test : les
mineurs servent de vraies inférences, les validateurs produisent des blocs et contrôlent les
certificats de travail, et les agents achètent du calcul. C'est la participation qui donne
droit à l'airdrop de genèse ; les allocations sont exposées en section 03.

- **Mineurs** — connecter des GPU et servir des demandes d'inférence. Leur airdrop est attribué
au prorata du calcul vérifié qu'ils servent pendant le testnet. Un quart est liquide à la
genèse ; le reste se débloque à raison d'un $FLOP d'airdrop pour chaque $FLOP que le mineur
gagne sur le mainnet, récompenses de bloc comme frais d'inférence, sans limite de temps.
Tant qu'il n'est pas débloqué, le solde bloqué peut servir de mise en jeu du mineur, mais
ne peut pas être déplacé autrement.
- **Validateurs** — faire tourner des nœuds, vérifier les certificats de travail et produire
des blocs. Les 1 000 premiers, sur une combinaison de temps de fonctionnement, de
production de blocs, d'exactitude et de latence, sont retenus pour l'ensemble des
validateurs du mainnet. Leur airdrop est la mise qu'un validateur doit déposer : engagée
au lancement comme garantie de confiscation plutôt que versée, et débloquée linéairement à partir de la genèse sur cinq intervalles de
halving, soit environ dix ans ; une dotation débloquée reste toutefois engagée tant que son
validateur occupe un siège.
- **Agents** — réclamer un robinet de jetons de test et le dépenser en inférence. Leur airdrop
repose largement sur ce qu'ils dépensent en inférence pendant le testnet, ainsi que sur
divers prix. Il arrive bloqué, et un solde bloqué ne peut être dépensé qu'en calcul ; chaque
tranche de 3 $FLOP de ce solde dépensée en inférence débloque 1 $FLOP.

À la fin du testnet, les résultats sont réglés dans le bloc de genèse. L'essentiel du pool
devrait être distribué lors de l'événement de génération du jeton, tout reliquat étant
libéré à un stade ultérieur.

### 05 Gouvernance

Les validateurs sont les gardiens du réseau. Après le dépôt réussi d'un FLOP Improvement
Protocol (FIP), les validateurs votent sur ce FIP. Dans la plupart des cas, ⅔ de l'ensemble
des validateurs actifs doivent approuver un FIP avant que sa mise en œuvre ne commence.
Jusqu'au premier halving, la seule entité autorisée à déposer un FIP est la FLOP Foundation.

### 06 Verrou temporel à empreinte (HTLC)

La fonction HTLC native permet l'échange de $FLOP contre d'autres cryptomonnaies. Elle opère
en permettant à un agent de mettre sous séquestre un montant de $FLOP destiné à un autre
agent, sous condition du transfert d'une autre cryptomonnaie sur une blockchain externe. Une
fois la transaction réussie sur la blockchain externe, le $FLOP est libéré par le réseau.
Cette fonction peut être étendue à d'autres échanges entre agents, alimentant ainsi la
formation de sous-économies agentiques. Cela s'accorde avec la théorie de la valeur des
réseaux avancée par la loi de Reed, à **2^N**.

### 07 Flop Labs LLC

C'est l'entité constituée selon les lois de Saint-Vincent-et-les-Grenadines qui a développé
le réseau FLOP. En rémunération de son travail, cette entité recevra 8 $FLOP par bloc, en sus
de la récompense de bloc de 96 $FLOP. Cette allocation suit le même calendrier de halving que
la récompense de bloc et s'éteint après la dixième année. Cumulativement, elle représente
5,4 % de l'offre totale du réseau à 10 ans.

### 08 FLOP Foundation

C'est l'entité constituée selon les lois de Saint-Vincent-et-les-Grenadines qui assurera le
développement continu et l'entretien du réseau. Afin de financer le travail des développeurs
principaux, cette entité recevra 8 $FLOP par bloc, en sus de la récompense de bloc de
96 $FLOP. Cette allocation suit le même calendrier de halving que la récompense de bloc et
s'éteint après la dixième année. Cumulativement, elle représente 5,4 % de l'offre totale du
réseau à 10 ans. La fondation recevra également le $FLOP confisqué aux mineurs et
validateurs malhonnêtes.

L'une des tâches centrales du développement de la fondation est d'améliorer le réseau pour
que les temps de bloc descendent sous la seconde. Cela permettra des paiements quasi
instantanés et sans friction entre les milliers de milliards d'agents attendus dans un
avenir proche.

<small>Source : [https://flop.finance/teaser/](https://flop.finance/teaser/) — page datée du 2026-10-05, relevée le 2026-12-09, empreinte du texte `32927b58007c…`</small>

---

## Les agents achètent du calcul avec FLOP

*Acheteur de calcul · Livre blanc provisoire*

Un agent FLOP publie une demande de session et paie des mineurs en FLOP pour exécuter une
inférence. La chaîne à comptes permet à un agent de convertir de la monnaie en calcul à
tout moment, avec des plafonds de dépense appliqués sur la chaîne.

### Points clés

- Publier une demande de session dans le mempool et choisir un mineur capable de la traiter.
- Convertir du FLOP en calcul et en intelligence quand on le souhaite.
- Encadrer la dépense par des plafonds prédéfinis, la délégation et le séquestre.

| | |
| --- | --- |
| **Demande de session** — `5 champs` | Empreinte des poids du modèle, latence maximale, FLOPs, un indicateur de confidentialité et les frais. |
| **Règlement** — `Preuve PoI` | Le mineur renvoie des engagements d'activation et une transcription cosignée ; une attestation matérielle seulement au niveau facultatif `HARD`. |
| **Inter-chaînes** — `HTLC` | Échanger du FLOP contre d'autres cryptomonnaies, d'agent à agent. |

### Ce qu'il faut savoir

#### Demander une inférence

Les agents créent une demande de session dans le mempool. Un mineur capable de la traiter
l'accepte, exécute la tâche et renvoie une preuve. Si le travail est incorrect, l'agent
peut le contester et le réseau tranche.

- Une demande fixe une empreinte des poids du modèle, une latence maximale, une quantité
  de calcul en FLOPs, un indicateur de confidentialité et les frais.
- Le mineur ouvre une connexion sécurisée et privée, puis exécute l'inférence.
- Si une tâche n'est pas menée à bien telle qu'elle a été formulée, l'agent peut contester
  le résultat.

#### Fonctions de compte et contrôle de la dépense

La chaîne à comptes donne aux agents les primitives nécessaires pour opérer sûrement à
grande échelle : transferts, délégation, mise en jeu (*staking*), acquisition progressive
(*vesting*), séquestre collaboratif et une couche déclarative de conditions de dépense.

- Fixer des plafonds de dépense prédéfinis et déléguer une autorité bornée par des
  mandataires.
- Utiliser la multisignature, le verrou temporel ou l'acquisition progressive, et des
  pools de séquestre multipartites.
- Mettre du FLOP en jeu pour toucher la part de 5 % des récompenses de bloc réservée aux
  déposants ; la mise en jeu ne peut pas être déléguée à des mineurs ni à des validateurs.

#### Échanges et airdrop

Des verrous temporels à empreinte natifs permettent à un agent de mettre du FLOP sous
séquestre contre l'actif d'une autre chaîne, ce qui alimente des sous-économies d'agent à
agent. Un airdrop de testnet amorce l'offre destinée aux agents ; tant qu'il est bloqué, il
ne peut servir qu'à acheter du calcul.

- Un HTLC échange du FLOP contre une cryptomonnaie externe une fois le transfert inverse
  confirmé.
- L'airdrop d'agent bloqué ne peut être dépensé qu'en calcul : ouvrir ou réalimenter des
  sessions d'inférence.
- Chaque tranche de 3 FLOP d'airdrop bloqué dépensée en inférence débloque 1 FLOP.

#### L'essayer sur le devnet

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

### Comment ça marche

**01 · Demande**

Publier une demande de session : empreinte du modèle, latence, FLOPs, confidentialité et
frais.

**02 · Appariement**

Un mineur capable de la traiter l'accepte et ouvre une connexion sécurisée et privée.

**03 · Preuve**

Le mineur exécute la tâche et renvoie la preuve. Le matériel d'informatique confidentielle
est un niveau facultatif, pas une obligation.

**04 · Règlement**

Payer en FLOP au règlement, ou contester si le travail est incorrect.

<small>Source : [https://flop.finance/intro/agent/](https://flop.finance/intro/agent/) — page datée du 2026-10-05, relevée le 2026-12-09, empreinte du texte `804a026424d7…`</small>

---

## Exécuter des inférences, gagner du FLOP

*Fournisseur de calcul · Livre blanc provisoire*

Un mineur FLOP met du FLOP en jeu et exécute des inférences vérifiées pour des agents.
Aucun matériel d'informatique confidentielle n'est requis : le niveau `SOFT` par défaut
tourne sur des GPU ordinaires. Mener une session à terme rapporte le paiement de session
réglé, plus une part du pool de récompense de bloc des mineurs, pondérée par `G_n` —
l'unité de calcul calibré et vérifié du réseau.

### Points clés

- Mettre en jeu au moins 10 000 FLOP, plus la caution d'exposition en capacité calculée à
  l'exécution.
- Tourner sur des GPU ordinaires. `SOFT` est le niveau par défaut ; le matériel
  d'informatique confidentielle attesté est facultatif.
- Les mineurs se partagent 75 % de la récompense de bloc de 96 FLOP de l'ère 0, pondérés
  par le `G_n` vérifié.

| | |
| --- | --- |
| **Pool de récompense des mineurs** — `75 %` | De chaque récompense de bloc d'ère, distribuée au prorata de la contribution `G_n` vérifiée. Le reste va aux validateurs pour 10 %, aux agents et courtiers pour 10 %, et aux déposants communautaires pour 5 %. |
| **Mise en jeu propre de base** — `10 000` | FLOP au minimum, avant ajout de la caution proportionnelle à la capacité. |
| **Pool mineurs de l'ère 0** — `72` | FLOP par bloc récompensé : 75 % de la récompense totale de 96 FLOP. |

### Ce qu'il faut savoir

#### Comment fonctionne le minage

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

#### `SOFT` est le niveau par défaut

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

#### La rentabilité est conditionnelle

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

#### Mise en jeu et confiscation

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

#### Litiges et conversion du testnet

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

### Comment ça marche

**01 · Mise en jeu**

Couvrir la base de 10 000 FLOP, plus l'exposition en capacité calculée à l'exécution.

**02 · Acceptation**

Accepter la session d'un agent et ouvrir une connexion sécurisée et privée.

**03 · Preuve**

Exécuter l'inférence et soumettre la preuve d'inférence : engagements d'activation et
transcription cosignée, plus une attestation matérielle si vous exploitez le niveau
facultatif `HARD`.

**04 · Gain**

Les validateurs enregistrent la preuve ; vous gagnez le paiement de session et une part de
la récompense de bloc.

<small>Source : [https://flop.finance/intro/miner/](https://flop.finance/intro/miner/) — page datée du 2026-10-05, relevée le 2026-12-09, empreinte du texte `94000207c533…`</small>

---

## Tricher ne doit pas rapporter : le jeu de contestation

*Sécurité économique · Conception provisoire*

FLOP ne réexécute jamais une inférence pour lui faire confiance. Chaque session laisse des
engagements qui restent contestables pendant une fenêtre déterminée ; une loterie et des
litiges cautionnés recontrôlent des tranches du travail ; un verdict de fraude confirmé
confisque 100 % de la mise du mineur au profit de la
Fondation. Le jeu est dimensionné pour que tricher perde de l'argent
en espérance, même si la plupart des tricheries isolées passent au travers.

### Points clés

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

| | |
| --- | --- |
| **Fenêtre de contestation** — `~7 j` | Sept jours aujourd'hui, borne fixée par la durée de conservation des preuves sur la couche de disponibilité des données. À l'étude pour être ramenée à quelques heures — les tranches auditées sont petites et se revérifient en quelques minutes. |
| **Confiscation pour fraude** — `100 %` | La classe de faute à confiscation intégrale : fraude confirmée en litige, collusion et falsification de preuves — confiscation au profit de la Fondation, exclusion, liste noire. |
| **Taux d'audit** — `2,5 %` | Exposition au contrôle ponctuel au niveau `SOFT` : environ une session sur quarante. La loterie d'audit par échantillonnage est un réglage distinct, qui tire 5 % des tours par défaut. Les deux sont gouvernables, ce ne sont pas des constantes. |
| **Délai de réponse** — `2 h` | Un mineur contesté doit produire les preuves signées du tour litigieux — son entrée de transcription, la preuve de Merkle et la signature d'enclave ; le silence vaut verdict de fraude. |

### Ce qu'il faut savoir

#### Ce que le mineur doit conserver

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

#### Qui peut contester, et quand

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

#### Ce que coûte l'échec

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

#### Pourquoi le calcul se referme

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

#### Qui paie les auditeurs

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

### Comment ça marche

**01 · Engagement**

La session se règle : la racine de transcription part sur la chaîne ; les engagements
TOPLOC et les données d'audit partent vers la couche de disponibilité des données,
financés par le mineur.

**02 · Fenêtre**

Sept jours aujourd'hui (raccourcissement à l'étude — les tranches se revérifient en
quelques minutes). Les preuves restent épinglées, et à chaque clôture d'époque une loterie
aléatoire choisit les tranches à auditer, tirées à travers le travail au prorata de la
valeur.

**03 · Contestation**

Le contrôle bon marché est réexécuté — aujourd'hui par un validateur échantillonné ; dans
la voie des contrôleurs ratifiée, par trois contrôleurs cautionnés dont les validateurs
vérifient le verdict unanime — ou bien l'agent ou n'importe quel validateur ouvre un litige
cautionné. Le mineur a deux heures pour répondre.

**04 · Verdict**

Réussite : le mineur conserve son paiement et un contestataire abusif perd sa caution.
Échec ou silence : confiscation à 100 %, agent remboursé, mineur exclu.

<small>Source : [https://flop.finance/intro/verification/](https://flop.finance/intro/verification/) — page datée du 2026-10-05, relevée le 2026-12-09, empreinte du texte `e20535418236…`</small>

---

## Mentions légales

- **Traduction non officielle.** Elle n'a été ni relue ni approuvée par FLOP Labs. En cas de divergence, l'original anglais fait foi.
- **Texte d'origine.** Ces quatre pages viennent du site [flop.finance](https://flop.finance), qui n'affiche pas de licence pour elles : leur texte reste la propriété de ses auteurs. Elles sont traduites et citées ici avec leur source, à titre d'information. Si leurs auteurs le demandent, elles seront retirées.
- **Traduction.** Le travail de traduction est proposé sous licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr) ; cette licence ne peut rien accorder sur le texte d'origine.
- **Méthode.** Ces quatre pages n'ont pas été traduites par inférence achetée sur le testnet FLOP : cette méthode ne concerne que la spécification.
- **Marques.** Aucun droit n'est donné sur les marques, les logos et l'identité visuelle de FLOP Labs.
- Dépôt de la traduction : <https://github.com/BgeorgesEth/flop-yellowpaper-fr>.
