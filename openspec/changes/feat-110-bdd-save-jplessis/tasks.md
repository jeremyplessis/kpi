# Tasks

## 1. Mécanisme de sauvegarde dans `BaseDonnees`

- [x] 1.1 Ajouter à `BaseDonnees` (`src/kpi/bdd/connexion.py`) la méthode
  `sauvegarder()` : copie `shutil.copy2` vers un nom temporaire
  `<nom-base>.sauvegarde-tmp` puis `os.replace` vers
  `<nom-base>.sauvegarde-<AAAA-MM-JJTHH-MM-SS>` (horodatage local,
  secondes résolues) dans le même dossier que la base, puis rotation :
  lister les fichiers du dossier correspondant au motif
  `<nom-base>.sauvegarde-*` (hors `-tmp`), trier par nom, supprimer les
  plus anciens au-delà de 7 ; un échec de suppression est signalé sans
  interrompre, un échec de copie lève une exception explicite.
  Vérification : test unitaire créant une base, appelant `sauvegarder()`,
  contrôlant le nom, le contenu (copie intégrale ouvrable) et la rotation.
- [x] 1.2 Écrire la détection en lecture seule
  `_modification_schema_necessaire()` dans `connexion.py` : tables et
  index du `SCHEMA` absents de `sqlite_master`, colonnes des migrations
  absentes (`PRAGMA table_info`), reconstruction `prestation` (colonne
  `detail`), passe 98 (anciennes colonnes `statut_contact_id` /
  `detail_prestation_id` sur `suivi_activite`).
  Aucune écriture : requêtes `SELECT`/`PRAGMA` uniquement. Vérification :
  test sur une base à jour → `False` ; sur des bases artificielles en
  état pré-migration (une par condition) → `True`.
- [x] 1.3 Brancher la sauvegarde dans `BaseDonnees.__init__` : si le
  fichier existait avant le `connect` ET que la détection renvoie
  `True`, appeler `sauvegarder()` avant `_creer_schema()` ; toute
  exception de sauvegarde empêche la migration (remonte au caller).
  Vérification : test ouvrant une base en état pré-migration → une
  sauvegarde créée AVANT la modification (contenu de la sauvegarde sans
  la colonne ajoutée) ; base à jour → aucune sauvegarde ; base inexistante
  → aucune sauvegarde et schéma créé.

## 2. PASSES de données au démarrage

- [x] 2.1 Ajouter à `DossierRepository` (`src/kpi/bdd/modeles.py`) les
  comptages sans écriture `compter_orphelins()` (événements
  `dossier_id IS NULL`) et `compter_reprises_cycle_vie()` (dossiers à
  fermer + personnes à dater, mêmes critères que
  `reprendre_dossiers_aboutis()` en `COUNT`). Vérification : tests sur
  base avec orphelins/dossiers aboutis (comptes > 0) puis après passe
  (comptes à 0), valeurs témoins documentées dans les docstrings.
- [x] 2.2 Dans `src/kpi/web/routes.py`, modifier `_rattacher_orphelins()`
  et `_reprendre_cycle_vie()` : ouvrir la base, compter avant d'écrire ;
  si le compte est non nul, appeler `sauvegarder()` puis exécuter la
  passe ; sinon ne rien écrire ni sauvegarder. Vérification : test
  démarre l'application (`ApplicationWeb`) sur une base corrompue
  volontairement (orphelins) → une sauvegarde créée, orphelins rattachés ;
  base propre → aucune sauvegarde supplémentaire au démarrage.

## 3. Rotation et cas limites

- [x] 3.1 Tester la rotation complète : créer 8 déclenchements successifs
  (ou pré-positionner 7 fichiers de sauvegarde factices datés puis en
  déclencher un) → exactement 7 sauvegardes restent, les plus anciennes
  supprimées, le fichier de base jamais touché. Vérification : assertion
  sur les noms restants (tri chronologique conservé) et présence de la
  base.
- [x] 3.2 Tester l'échec de sauvegarde : répertoire en lecture seule (ou
  mock de `shutil.copy2` échouant) lors d'une ouverture en état
  pré-migration → l'exception remonte, la base n'est PAS migrée
  (la colonne manquante le reste). Vérification : assertion sur
  l'état du schéma après l'échec.

## 4. Tests d'ensemble et style

- [x] 4.1 Lancer la suite complète :
  `.venv/bin/python -m unittest discover -s tests` et
  `.venv/bin/pycodestyle src/ tests/` → tout passe, aucune régression
  (en particulier `test_web.py`, `test_bdd.py`, `test_lanceur.py`
  qui créent des bases : vérifier qu'aucune sauvegarde parasite n'y est
  créée, les bases de test étant créées vierges).

## 5. Documentation

- [x] 5.1 Documentation technique (`documentation/technique/`) : page ou
  section dédiée au mécanisme (détection, nommage, rotation, schéma
  mermaid de la séquence connecter → détecter → sauvegarder → migrer,
  échec de sauvegarde bloquant) ; mise à jour de l'`architecture.md`
  si le flux d'initialisation y est décrit.
- [x] 5.2 Documentation utilisateur
  (`documentation/utilisateur/`) : expliquer les fichiers
  `kpi.sqlite3.sauvegarde-...` qui peuvent apparaître à côté de la base,
  la limite de 7, et la restauration manuelle (remplacer le fichier de
  base par la sauvegarde, application fermée). Relier depuis le README
  utilisateur si pertinent.

## 6. Amendement du test manuel : une seule sauvegarde par lancement

- [x] 6.1 Ajouter `sauvegarder_une_fois()` à `BaseDonnees` (registre
  `_SAUVEGARDES_PRIS` par processus, marqué après copie réussie) et
  remplacer les trois appels `sauvegarder()` des points de déclenchement
  (détection de schéma, deux passes de données). Vérification : test
  « migration + orphelins + cycle de vie au même lancement → 1 seule
  sauvegarde » et test « lancement suivant → nouvelle sauvegarde ».
