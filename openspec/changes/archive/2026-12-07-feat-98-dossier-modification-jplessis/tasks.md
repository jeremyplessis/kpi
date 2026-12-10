# Tasks

## 1. Schéma : statut sur la personne, entité prestation, colonnes retirées

- [x] 1.1 Ajouter la colonne `personne.statut_contact_id` (référence
  `statut_contact`) dans le schéma et la migration idempotente de
  `BaseDonnees._migrer_schema`, et vérifier qu'une base vierge et une
  base existante obtiennent la colonne (test `test_bdd.py`)
- [x] 1.2 Reconstruire la table `prestation` en `(id, nom, detail,
  actif)` avec index unique `(nom, COALESCE(detail, ''))` dans le
  schéma et la migration (levée de `nom UNIQUE`), et vérifier que les
  ids sont conservés et qu'un couple et un nom seul coexistent (test
  `test_bdd.py`)
- [x] 1.3 Retirer `statut_contact_id` et `detail_prestation_id` (et
  leurs index) de `suivi_activite` dans le schéma et la migration, et
  vérifier que les colonnes disparaissent d'une base existante et
  n'existent pas sur une base vierge (test `test_bdd.py`)

## 2. Référentiels et personnes : couples et statut stocké

- [x] 2.1 Retirer `detail_prestation` des référentiels gérés
  (`TABLES_REFERENTIELLES`, `COLONNES_UTILISATION`, page « Listes »)
  et étendre `compter_utilisation("prestation", …)` à
  `dossier.prestation_id` ; vérifier via `test_bdd.py` que le retrait
  d'un couple utilisé par un dossier seul est refusé
- [x] 2.2 Implémenter `obtenir_ou_creer_couple(nom, détail)` et les
  listes distinctes (noms, détails) dans `ReferentielRepository`, et
  vérifier par test : création d'un couple inconnu, réutilisation
  d'un couple existant, tolérance d'un détail vide
- [x] 2.3 Remplacer la dérivation du statut par la lecture de
  `personne.statut_contact_id` (cartes, en-tête, remontée « +
  Dossier ») et faire évoluer le statut uniquement par le passage
  client automatique (définitif, `date_passage_client`) et le
  formulaire du dossier ; vérifier par tests les scénarios du
  requirement « Statut « client » définitif » (`test_bdd.py`,
  `test_web.py`)
- [x] 2.4 Retirer le champ « Statut » du formulaire d'événement (ajout,
  modification, gabarits et pré-remplissage) et faire alimenter le
  statut stocké de la personne par le champ statut du « + Dossier » ;
  vérifier par tests l'absence du champ, l'événement enregistré sans
  statut et le statut de la personne créée (`test_web.py`)

## 3. Migration des données existantes et import

- [x] 3.1 Écrire la passe de démarrage idempotente : statut stocké
  des personnes (statut du dernier événement, ou « client » si passage
  client) puis suppression de `statut_contact_id` ; couples des
  événements puis suppression de `detail_prestation_id` et de la table
  `detail_prestation` ; couples des dossiers (dernier détail connu),
  et vérifier par tests la migration d'une base pré-remplie avec
  valeurs témoins calculées à la main puis l'idempotence au second
  démarrage (`test_bdd.py`)
- [x] 3.2 Aligner `outils/import_initial.py` : résolution des couples,
  plus de statut sur les événements (le statut stocké de chaque
  personne importée reçoit le statut de sa dernière ligne), et
  vérifier l'import de test (`test_import_excel.py`)

## 4. Formulaire de modification du dossier

- [x] 4.1 Créer le gabarit `modifier_dossier.html` (blocs Personne —
  nom figé, téléphone, email, statut — et Prestation — nom, détail —,
  pré-rempli, erreurs par champ), et vérifier le rendu pré-rempli par
  test (`test_web.py`)
- [x] 4.2 Implémenter `GET /dossier/{id}/modifier` et
  `POST /dossier/{id}/modifier` (origine vérifiée, téléphone unique
  hors personne courante, statut non rétrogradable pour une cliente,
  résolution du couple, redirection avec bandeau « Dossier modifié. »,
  réaffichage 400 avec valeurs saisies), et vérifier par tests tous
  les scénarios du requirement « Formulaire de modification d'un
  dossier (hors événements) » (`test_web.py`)
- [x] 4.3 Ajouter l'icône de modification ✏️ à côté de l'icône de
  suppression dans l'en-tête du dossier (`dossier_detail.html`) et
  sur chaque carte (`evenements.html`), sans altérer lien principal,
  liseré ni badges, et vérifier par tests leur présence, leur cible
  et l'inertie des éléments voisins (`test_web.py`)
- [x] 4.4 Rendre l'abandon du formulaire contextuel : l'icône ✏️ d'une
  carte porte `retour=liste` pour que « Annuler » / « Fermer » ramènent
  à la liste des dossiers (l'accès par l'icône ✏️ de l'en-tête du
  dossier ramène à l'écran du dossier, y compris sur le formulaire
  réaffiché après erreur), et vérifier chaque cas par test
  (`test_web.py`)
- [x] 4.5 Rendre la redirection de succès contextuelle : le POST portant
  `retour=liste` ramène à la liste des dossiers avec le bandeau
  « Dossier modifié. », sinon vers l'écran du dossier, et vérifier
  chaque cas par test (`test_web.py`)

## 5. Lectures, filtres et page « Listes »

- [x] 5.1 Faire lire aux cartes et à l'en-tête du dossier le nom et
  le détail de la prestation du dossier (plus le dernier événement),
  et retirer la colonne Statut du tableau des événements du dossier,
  et vérifier par test l'affichage « Nom — Détail » même sans
  événement porteur (`test_web.py`)
- [x] 5.2 Appliquer les nouveaux fondements des filtres : statut,
  téléphone, email lus sur la personne (statut stocké), nom et détail
  de prestation lus sur la prestation du dossier, autres filtres
  inchangés ; vérifier par test le scénario « Filtres statut et détail
  lus sur le dossier » (`test_web.py`)
- [x] 5.3 Mettre à jour la page « Listes » : suppression de la liste
  « Détails de prestation », affichage des prestations en couples
  (« Nom — Détail »), retrait/renommage cohérents avec les couples,
  et vérifier par tests l'affichage et la protection D75
  (`test_web.py`)

## 6. Moteur KPI

- [x] 6.1 Adapter la dimension « statut » des indicateurs (demandeurs
  ouverts, nombre de conversions, taux de conversion) : lecture du
  statut stocké de la personne, défaut « prospect », et vérifier par
  tests avec valeurs témoins recalculées à la main, y compris le
  scénario « Statut vide = prospect » (`test_calculs_kpi.py`)
- [x] 6.2 Vérifier les écrans KPI (hiérarchies, catégorie « Tous »,
  camemberts statut — canal, graphiques) sur la nouvelle source du
  statut, et vérifier par tests les scénarios des specs
  `taux-conversion` et `consultation-kpi` (`test_kpi_web.py`)

## 7. Documentation

- [x] 7.1 Mettre à jour la documentation technique (modèle de
  données des trois entités, migration, schéma mermaid du modèle,
  routes de modification, adaptation du moteur KPI) et vérifier que
  chaque fonctionnalité nouvelle y est illustrée
  (`documentation/technique/`)
- [x] 7.2 Mettre à jour la documentation utilisateur (guide de la
  modification d'un dossier : accès depuis le détail et la liste,
  champs, règles du statut, saisie d'événement sans statut), et
  vérifier que les exemples correspondent aux écrans réels
  (`documentation/utilisateur/`)

## Workflow follow-up

- Test manuel par l'utilisatrice (boutons, formulaire, migration sur
  copie de la base réelle).
- Commit de l'implémentation, archivage du change, mise à jour du
  `CHANGELOG.md`, push et merge request (workflow
  « traiter-demande »).
