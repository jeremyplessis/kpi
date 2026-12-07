# Proposal

## Why

L'application modifie la base SQLite automatiquement : à chaque ouverture de
connexion elle recrée le schéma manquant et applique les migrations
(`src/kpi/bdd/connexion.py`), et au démarrage du serveur elle rejoue des
passes de correction de données (rattachement des orphelins, reprise du cycle
de vie prospect → client). Ces mécanismes sont idempotents et testés, mais ils
s'exécutent sans témoin : si une passe se comportait de façon inattendue sur
les données réelles, l'utilisatrice n'aurait aucun état antérieur auquel
revenir. Une sauvegarde horodatée automatique, prise juste avant la
modification effective, fournit ce filet de sécurité au coût d'une copie de
fichier.

## What Changes

- Avant toute **modification effective du schéma** (table, colonne, index
  manquant, reconstruction de table, migration de données intégrée à
  `_migrer_schema`), une copie horodatée du fichier de base est créée **dans
  le même dossier** que la base, avant l'écriture.
- Avant chaque **passe de correction de données automatique** du démarrage
  (rattachement des événements orphelins, reprise du cycle de vie prospect →
  client), une copie horodatée est prise si — et seulement si — la passe va
  réellement écrire.
- Les sauvegardes sont **bornées à 7** : au-delà, les plus anciennes sont
  supprimées (rotation).
- Les passes rejouées sans effet (base déjà à jour, pas d'orphelin) **ne
  déclenchent aucune sauvegarde** : le mécanisme étant idempotent et rejoué à
  chaque ouverture de connexion, une sauvegarde systématique écraserait la
  rotation en quelques requêtes HTTP.
- **Une seule sauvegarde par lancement** (amendement du test manuel) :
  la première modification effective du lancement prend le témoin de
  l'état antérieur, les suivantes n'en prennent plus.
- Une base créée pour la première fois (fichier inexistant) n'est pas
  sauvegardée : il n'existe rien à préserver.

## Capabilities

### New Capabilities

- `sauvegarde-bdd` : sauvegardes horodatées automatiques du fichier SQLite
  avant toute modification effective du schéma ou correction automatique de
  données, avec rotation limitée à 7 copies conservées au même emplacement
  que la base.

### Modified Capabilities

(Aucune : les comportements de lancement et de migration existants ne
changent pas de spécification, ils gagnent une sauvegarde préalable.)

## Impact

- `src/kpi/bdd/connexion.py` : détection d'une modification effective du
  schéma avant écriture, copie horodatée du fichier avant la modification,
  rotation des sauvegardes.
- `src/kpi/web/routes.py` : passes de correction de données du démarrage
  (`_rattacher_orphelins`, `_reprendre_cycle_vie`) — détection d'écriture et
  sauvegarde préalable.
- `src/kpi/bdd/modeles.py` : éventuelle méthode de comptage sans écriture
  pour détecter si une passe va écrire (repository pattern respecté).
- `tests/test_bdd.py` (ou fichier dédié) : tests de la sauvegarde, de
  l'horodatage, de la rotation à 7 et de l'absence de sauvegarde quand rien
  n'est à modifier.
- Documentation technique et utilisateur : mécanisme de sauvegarde, nommage
  des fichiers, rotation, restauration manuelle (copier/déplacer le fichier).
- Hors périmètre : les outils manuels (`outils/import_initial.py`,
  `outils/rattacher_dossiers.py`) sont pilotés explicitement par
  l'utilisatrice, ils ne déclenchent pas la sauvegarde automatique.
