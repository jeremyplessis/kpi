# Spécification des sauvegardes horodatées de la base

## Purpose

La base SQLite est un fichier unique : sa sauvegarde se réduit à une copie du
fichier. Cette capability garantit qu'avant la première modification
effective d'un lancement — de schéma ou de correction automatique de
données — une copie horodatée de l'état antérieur est conservée au même
emplacement (au plus une par lancement, rotation à 7), pour permettre une
restauration manuelle.

## Requirements

### Requirement: Sauvegarde horodatée avant modification effective du schéma

Le système SHALL créer une copie horodatée du fichier de base dans le même
dossier que la base, AVANT d'écrire toute modification effective du schéma
(table, colonne, index, reconstruction de table, migration de données
intégrée à l'initialisation de la connexion). La copie SHALL refléter
l'état exact du fichier avant la modification et son nom SHALL porter un
horodatage lisible et ordonné chronologiquement.

#### Scenario: Colonne manquante

- **WHEN** une base existante est ouverte alors qu'une colonne attendue par
  une migration est absente
- **THEN** une copie horodatée du fichier est créée dans le même dossier
  avant l'ajout de la colonne
- **AND** le fichier original est ensuite modifié par la migration

#### Scenario: Schéma déjà à jour

- **WHEN** une base déjà à jour est ouverte (aucune table, colonne ni index
  manquant, aucune passe de migration à jouer)
- **THEN** aucun nouveau fichier de sauvegarde n'est créé

#### Scenario: Première création

- **WHEN** le fichier de base n'existe pas encore à l'ouverture
- **THEN** aucune sauvegarde n'est créée (il n'existe aucun état antérieur
  à préserver) et le schéma est créé normalement

### Requirement: Au plus une sauvegarde par lancement

Le système SHALL créer au plus une sauvegarde par lancement de
l'application : la première modification effective du lancement (schéma
ou passe de correction de données) prend le témoin de l'état antérieur au
lancement, et les modifications effectives suivantes du même lancement
SHALL NOT créer de sauvegarde supplémentaire. Un lancement ultérieur qui
modifie à nouveau la base SHALL pouvoir prendre une nouvelle sauvegarde.

#### Scenario: Plusieurs modifications au même lancement

- **WHEN** un lancement enchaîne une migration de schéma, puis un
  rattachement d'événements orphelins, puis une reprise du cycle de vie
  prospect → client
- **THEN** exactement une sauvegarde est créée pour ce lancement
- **AND** elle reflète l'état antérieur au lancement

#### Scenario: Lancement suivant

- **WHEN** l'application est relancée plus tard et qu'une nouvelle
  modification effective doit être écrite
- **THEN** une nouvelle sauvegarde est créée (la rotation s'applique)

### Requirement: Sauvegarde horodatée avant correction automatique de données

Le système SHALL créer une copie horodatée du fichier de base, dans le même
dossier, AVANT d'exécuter une passe de correction automatique de données au
démarrage de l'application (rattachement des événements orphelins, reprise
du cycle de vie prospect → client), si et seulement si la passe va
réellement écrire au moins une ligne ET qu'aucune sauvegarde n'a déjà été
prise pour ce lancement (voir « Au plus une sauvegarde par lancement »).

#### Scenario: Orphelins présents au démarrage

- **WHEN** l'application démarre alors que des événements orphelins seront
  rattachés à un dossier, sans autre modification effective ce lancement
- **THEN** une copie horodatée du fichier est créée avant le rattachement

#### Scenario: Rien à corriger au démarrage

- **WHEN** l'application démarre alors qu'aucune passe de correction n'a
  d'écriture à faire (aucun orphelin, aucun dossier abouti à reprendre)
- **THEN** aucun nouveau fichier de sauvegarde n'est créé

### Requirement: Rotation bornée à 7 sauvegardes

Le système SHALL conserver au maximum 7 fichiers de sauvegarde horodatés
pour une même base : dès qu'une nouvelle sauvegarde porte le total au-delà
de 7, les plus anciennes SHALL être supprimées. Les fichiers de sauvegarde
ne SHALL jamais être confondus avec le fichier de base lui-même lors de la
rotation.

#### Scenario: Neuvième sauvegarde

- **WHEN** une nouvelle sauvegarde est créée alors que 7 sauvegardes
  existent déjà pour la même base
- **THEN** la sauvegarde la plus ancienne est supprimée après la création
- **AND** exactement 7 sauvegardes restent présentes

#### Scenario: Rotation sans perte de la base

- **WHEN** la rotation s'exécute
- **THEN** le fichier de base actif n'est jamais supprimé ni modifié par la
  rotation

### Requirement: Restauration manuelle

Les fichiers de sauvegarde SHALL être des copies binaires complètes et
autonomes du fichier SQLite, utilisables tels quels : la restauration
s'effectue manuellement en remplaçant le fichier de base par la copie
choisie, application fermée. Le système ne fournit pas de commande de
restoration automatique.

#### Scenario: Restauration après incident

- **WHEN** une passe automatique a produit un résultat inattendu et
  l'utilisatrice remplace le fichier de base par une sauvegarde antérieure,
  application fermée
- **THEN** l'application démarre sur l'état restauré et applique à nouveau
  ses passes automatiques idempotentes sans perte de données
