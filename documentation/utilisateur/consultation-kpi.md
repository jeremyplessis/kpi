# 📊 Guide : l'écran de consultation des KPI

Ce document décrit l'écran web de consultation des indicateurs clés
(« KPI »), accessible depuis le lien **KPI** dans la barre de navigation.

**Parcours pour consulter ses indicateurs** :

```mermaid
flowchart TD
    A["🏠 Ouvrir l'application"] --> B["📊 Cliquer sur « KPI »<br/>dans la barre de navigation"]
    B --> C{"Que veut-on voir ?"}
    C -- "Vue d'ensemble" --> D["🃏 Le tableau de bord<br/>une carte par indicateur"]
    C -- "Un indicateur précis" --> E["🔽 Choisir dans la liste déroulante<br/>+ « Appliquer les filtres »"]
    D --> F["🖱️ Cliquer sur une carte"]
    E --> G["📈 Page de détail<br/>tableau + graphique"]
    F --> G
    G --> H["📅 Changer la période si besoin<br/>(Du / au, puis « Appliquer les filtres »)"]
```

## 📊 Le tableau de bord

Quand aucun indicateur n'est sélectionné, la page **KPI** affiche un
**tableau de bord** synthétique : une carte par indicateur, avec :

- le **libellé** de l'indicateur ;
- la **valeur agrégée** sur la période filtrée (total pour les
  comptages, taux en pourcentage pour les deux indicateurs de taux) ;
- un **sparkline** (mini-graphique de tendance mensuelle) quand la
  période couvre au moins deux mois.

Chaque carte est **cliquable** : elle renvoie vers le détail de
l'indicateur concerné, en conservant les filtres de période actifs.

| Carte | Valeur affichée sur la carte |
|---|---|
| Nombre de prospects | Total de prospects sur la période |
| Nombre de demandes | Total de demandes (dédoublonnées) sur la période |
| Taux de ghosting | Moyenne des taux mensuels, en % |
| RDV par canal | Total de RDV sur la période |
| Nombre de conversions | Total de confirmations sur la période |
| Taux de conversion | Taux global sur la période, en % |

## 📖 Les indicateurs, un par un

| Indicateur | Ce que ça mesure | Détail affiché par… |
|---|---|---|
| **Nombre de prospects** | Les événements où le contact est encore « prospect » | année, mois, canal |
| **Nombre de demandes** | Les demandes reçues (action « Demande » ou « Réservation ») — une même personne ne compte qu'une fois par mois | année, mois, canal |
| **Taux de ghosting** | La part des demandes d'un mois restées sans réponse du contact (jamais négative) | année, mois — page dédiée avec demandes/réponses |
| **RDV par canal** | Les rendez-vous obtenus (action photographe « RDV ») | année, canal de réponse |
| **Nombre de conversions** | Les « Confirmation » envoyées par la photographe | année, statut, canal |
| **Taux de conversion** | Le pourcentage de demandes non ghostées (le contact a répondu) qui se sont conclues par une « Confirmation » dans la période | année, statut, canal — avec demandes et confirmations |

> 💡 Les regroupements par canal utilisent la valeur obligatoire
> « canal non défini » : un événement sans canal y est compté avec
> ceux qui le portent explicitement, jamais sous une étiquette
> « (vide) ». Les actions obligatoires « Demande » (contact) et
> « Réponse » (photographe, neutre pour les indicateurs) sont des
> actions pleines : une « Demande » compte comme une demande.

## 📅 Filtrer par période

Le formulaire en haut de la page permet de restreindre l'affichage à
une période :

- **Du** : année et mois de début (vide = depuis le début) ;
- **au** : année et mois de fin (vide = jusqu'à aujourd'hui).

Le bouton **Appliquer les filtres** recharge la page avec la période
choisie. Le lien **Effacer les filtres** revient à la période complète.

Les filtres s'appliquent à la fois au tableau de bord et aux pages
détaillées des indicateurs.

## 🔍 Consulter le détail d'un indicateur

Sélectionnez un indicateur dans la liste déroulante puis cliquez sur
**Appliquer les filtres** (ou cliquez directement sur une carte du
tableau de bord). La page affiche alors :

- la **description** de l'indicateur (ce qu'il mesure exactement) ;
- le **tableau des données** (regroupées selon les dimensions de
  l'indicateur, avec dépliage pour les tableaux multi-niveaux) ;
- un **graphique** adapté au nombre de dimensions.

### 👻 Taux de ghosting

L'indicateur « Taux de ghosting » dispose d'une page dédiée
avec le détail mensuel : nombre de demandes,
nombre de réponses et taux pour chaque mois, plus un graphique combiné
(barres demandes/réponses + courbe du taux).

### 💼 Taux de conversion

La page du « Taux de conversion » détaille, par année, statut et canal
(le **statut** est celui de la personne — prospect ou client —, tel
qu'affiché sur ses dossiers ; une personne sans statut compte comme
« prospect ») :
le nombre de **demandes non ghostées** (le contact a répondu) et le nombre
de **confirmations** conclues dans la période, d'où est recalculé le taux.
La carte du tableau de bord affiche le taux global de la période, calculé
à partir de ces mêmes compteurs (jamais en faisant la moyenne des taux).

## 🧭 Navigation

Les trois écrans de l'application et leurs liens :

```mermaid
flowchart LR
    SAISIE["✍️ Saisie"]
    KPI["📊 KPI"]
    LISTES["🎛️ Listes"]
    DETAIL["🔍 Détail d'un indicateur"]
    GHOST["👻 Taux de ghosting"]
    SAISIE <--> KPI
    SAISIE <--> LISTES
    KPI <--> LISTES
    KPI --> DETAIL
    KPI --> GHOST
```

| Lien | Page |
|---|---|
| Saisie | formulaire de saisie du suivi |
| KPI | tableau de bord et consultation des indicateurs |
| Listes | gestion des valeurs des listes déroulantes |
