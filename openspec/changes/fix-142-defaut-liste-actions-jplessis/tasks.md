# Tasks

## 1. Schéma : deux référentiels d'action

- [ ] 1.1 Dans `src/kpi/bdd/connexion.py` : remplacer la table
  `action` par `action_contact` et `action_photographe` (même gabarit
  que `canal`), recâbler `suivi_activite.action_public_id` vers
  `action_contact` et `suivi_activite.action_photographe_id` vers
  `action_photographe` (FK, index). Vérification : ouverture d'une
  base vierge, tables et index présents ; suite `tests/test_bdd.py`
  sur le schéma au vert.

## 2. Catalogue, amorçage et migration

- [ ] 2.1 Dans `src/kpi/bdd/obligatoires.py` : catalogue
  `("action_contact", "action_demande", "Demande", None)` et
  `("action_photographe", "action_reponse", "Réponse", None)` ;
  `ANCIENS_NOMS` étendu (`dict[..., tuple[str, ...]]`, anciens noms
  « non définie » et « action non définie » pour l'action) ; migration
  de la clé `parametre` `obligatoire.action.action_non_definie` vers
  `obligatoire.action_contact.action_demande`. Vérification : tests
  unittest dédiés (catalogle garanti, migration de clé, idempotence).
- [ ] 2.2 Passes de migration à l'ouverture : fusion du doublon
  « Demande » ordinaire dans la valeur obligatoire (patron
  `_fusionner_tiret_action`) ; fusion du tiret adaptée ; éclatement
  `_eclater_action` (copie selon l'usage, inutilisées dans les deux
  listes, re-pointage par colonne, références photographe de
  l'obligatoire → « Réponse », fusion du « Réponse » photographe,
  suppression de `action`), transactionnelle et idempotente.
  Vérification : tests de migration (éclatement selon l'usage,
  inutilisées, cas particuliers, base déjà migrée non réécrite).

## 3. Dépôts et garde-fous

- [ ] 3.1 Dans `src/kpi/bdd/modeles.py` : `TABLES_REFERENTIELLES`,
  `COLONNES_UTILISATION` (`action_contact` → `action_public_id`,
  `action_photographe` → `action_photographe_id`), jointures des
  requêtes vers les deux tables, garde-fous de retrait
  (obligatoire/utilisée) par liste. Vérification : tests
  `ReferentielRepository` (retrait refusé/autorisé par liste,
  compteurs par colonne).
- [ ] 3.2 Adapter `outils/import_initial.py` : création des actions
  du classeur dans le référentiel de leur colonne. Vérification :
  suite `tests/test_import_excel.py` au vert.

## 4. Web : formulaires et page « Listes »

- [ ] 4.1 Dans `src/kpi/web/routes.py` et les gabarits :
  `_defauts_obligatoires` résout « Action du contact » par
  `nom_obligatoire("action_contact", "action_demande")` et « Action
  de la photographe » par `nom_obligatoire("action_photographe",
  "action_reponse")` (finit le test nominal `est_active`) ;
  `_normaliser_defauts` couvre les deux champs ; page `/listes` en
  deux sections d'actions (ajout, renommage, retrait, badges,
  compteurs). Vérification : tests web des défauts
  (« Demande »/« Réponse »), du repli du vide, et de la page
  `/listes`.

## 5. KPI et tests transverses

- [ ] 5.1 Vérifier le moteur `src/kpi/kpi/indicateurs.py` sans
  changement de règles (résolution par nom) : « Demande » contact =
  demande, « Réponse » contact = réponse, « Réponse » photographe
  neutre ; mette à jour `tests/test_calculs_kpi.py` (témoin des
  événements historiques re-pointés comptés comme demandes).
  Vérification : suite `test_calculs_kpi.py` au vert.
- [ ] 5.2 Mettre à jour `tests/test_bdd.py` et `tests/test_web.py`
  pour l'ensemble du change (catalogue, migration, défauts, deux
  sections). Vérification : suites complètes au vert
  (`.venv/bin/python -m unittest discover -s tests`).

## 6. Documentation

- [ ] 6.1 Mettre à jour `documentation/technique/`
  (`valeurs-obligatoires.md`, `architecture.md` : schéma deux tables,
  `listes-saisissables.md`) et la documentation utilisateur
  (`saisie-suivi.md` : deux listes et défauts « Demande » /
  « Réponse » ; `consultation-kpi.md` : conséquence KPI du
  re-pointage). Vérification : relecture des passages mentionnant
  « action non définie » ou la liste « Actions » unique, aucun reste
  obsolète.

## Workflow follow-up

- Test manuel : ouvrir l'application sur la base réelle (sauvegardée
  au préalable), contrôler la migration (deux sections d'actions,
  « Demande » et « Réponse » obligatoires, événements re-pointés),
  les défauts des formulaires et les KPI.
- Archiver le change OpenSpec, valider les specs, rédiger le
  CHANGELOG, committer, pousser la branche, créer et merger la MR.
