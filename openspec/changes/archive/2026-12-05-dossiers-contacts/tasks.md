# Tasks: Modélisation des contacts et des dossiers (D2)

## 1. Migration du schéma (idempotente)

- [x] 1.1 Ajouter la table `dossier` dans `SCHEMA` (`src/kpi/bdd/connexion.py`) — verify: `CREATE TABLE IF NOT EXISTS`, réouverture idempotente
- [x] 1.2 Ajouter dans `_migrer_schema()` : `telephone`, `email`, `date_passage_client` sur `personne` ; `dossier_id` sur `suivi_activite` (pattern `PRAGMA table_info` comme `ordre_saisie`) — verify: `tests/test_bdd.py` (base existante migrée, réouverture idempotente)
- [x] 1.3 Index : `idx_suivi_dossier`, `idx_dossier_personne`, index unique partiel sur `personne.telephone` — verify: `PRAGMA index_list`

## 2. Coordonnées personne (B1)

- [x] 2.1 `PersonneRepository` : étendre `obtenir_ou_creer(nom, telephone, email)`, ajouter `definir_coordonnees()` et `obtenir()` — verify: `tests/test_bdd.py`
- [x] 2.2 Route + template : champs téléphone/email dans `saisie.html` quand la personne est nouvelle — verify: `tests/test_web.py`
- [x] 2.3 Unicité du téléphone : refuser la création si le téléphone existe déjà — verify: test

## 3. Table dossier et règles de rattachement (B4)

- [x] 3.1 `DossierRepository` dans `modeles.py` : `creer()`, `ouvert_pour(personne_id)`, `lister_par_personne()` — verify: `tests/test_bdd.py`
- [x] 3.2 `EvenementSuivi.dossier_id` (`src/kpi/suivi.py`) + `SuiviRepository.ajouter()` applique ouverture/rattachement — verify: scénario demande → dossier créé ; scénario événement suivant → rattaché
- [x] 3.3 Route web : liste déroulante des dossiers de la personne dans `saisie.html`, pré-sélection du dossier ouvert — verify: `tests/test_web.py`
- [x] 3.4 Clôture : un dossier avec un événement `Refus` (public) ou `Confirmation` (photographe) n'est plus « ouvert » — verify: test

## 4. Date de passage client (B5)

- [x] 4.1 Dans `SuiviRepository.ajouter()` / `mettre_a_jour()` : si `statut_contact == "client"` et `date_passage_client IS NULL` → renseigner avec la date de l'événement — verify: `tests/test_bdd.py` (premier client daté, ultérieurs ignorés)

## 5. Spécification et vérifications globales

- [x] 5.1 Créer la capability `openspec/specs/contacts-dossiers/spec.md` (sync depuis le delta) — verify: cohérent
- [x] 5.2 `.venv/bin/python -m unittest discover -s tests` — tous les tests passent, non-régression des KPI existants (ils ignorent `dossier_id`)
- [x] 5.3 `.venv/bin/pycodestyle src/ tests/` — PEP 8 respecté
- [x] 5.4 Vérifier sur une copie de la vraie base que la migration s'applique sans perte — verify: `suivi_activite` inchangé, `dossier_id` NULL partout

---

# Amendement (5 décembre 2026) : refonte de l'écran « Evénements » (R1-R7)

## 6. Schéma et fermeture du dossier

- [x] 6.1 Ajouter dans `_migrer_schema()` : `fermeture_motif`,
  `fermeture_date` sur `dossier` ; table `parametre` (clé/valeur) —
  verify: idempotence, `tests/test_bdd.py`
- [x] 6.2 `DossierRepository` : `fermer_ghost()`, `rouvrir_si_ferme()`,
  renseigner la fermeture aux événements Refus/Confirmation — verify:
  tests scénarios fermeture/réouverture
- [x] 6.3 `DossierRepository.etat_affichage()` : motif de fermeture sinon
  dernier événement marquant sinon « Demande » — verify: tests
- [x] 6.4 `ParametreRepository` + seuils `seuil_alerte_jours` (défaut 7)
  et `seuil_inactivite_jours` (défaut 30), badge candidat ghosting,
  surbrillance sans mouvement — verify: tests

## 7. Bouton « + Dossier » (R1)

- [x] 7.1 Gabarit `nouveau_dossier.html` : trois blocs personne /
  prestation / premier événement, détection de personne existante,
  création guidée de prestation (nom + détail) — verify: `tests/test_web.py`
- [x] 7.2 Route `POST /dossier` : validations (premier événement
  obligatoire, listes fermées, origine), création personne+dossier+
  événement, redirection `/dossier/{id}` — verify: tests scénarios

## 8. Liste des dossiers et écran détail (R7)

- [x] 8.1 Requête dossiers groupés par date de dernier événement (ordre
  décroissant), filtres appliqués aux dossiers — verify: `tests/test_bdd.py`
- [x] 8.2 Route `/` : groupes date + ligne horizontale + cartes (max 3 par
  ligne, grille CSS), pagination 5 dates par page — verify: `tests/test_web.py`
- [x] 8.3 Contenu de la carte : personne, statut, prestation (nom +
  détail), état, badge inactif — verify: tests
- [x] 8.4 Écran `/dossier/{id}` : en-tête, événements du dossier (ordre de
  saisie), ajout/modification/suppression réutilisant les routes
  existantes, bouton « Ghost », retour liste — verify: tests
- [x] 8.5 Bandeau d'alertes : décomptes « sans mouvement » (> 7 jours) et
  « candidats au ghosting » (> 30 jours), vues filtrées
  `alerte=sans_mouvement` / `alerte=candidat_ghost` combinables aux
  filtres et à la pagination, bandeau masqué si vide, comptage
  indépendant des filtres — verify: `tests/test_web.py`

## 9. Filtres (R2-R6)

- [x] 9.1 Masquer les filtres secondaires derrière « Filtres avancés »
  (toggle + paramètre `filtres_avances=1` conservé par « Filtrer ») —
  verify: tests
- [x] 9.2 Filtres complémentaires : téléphone, email, statut personne,
  prestation, détail, provenance, état du dossier — verify: tests
- [x] 9.3 R2-R4 non-régression : « Personne… », « Filtrer », « Effacer
  les filtres » inchangés — verify: tests existants

## 10. Rattachement rétroactif

- [x] 10.1 Outil `outils/rattacher_dossiers.py` : rejeu des règles
  d'ouverture/rattachement sur les orphelins, dossiers implicites,
  idempotence, rapport — verify: `tests/test_bdd.py` + copie vraie base
- [x] 10.2 Migration intégrée au démarrage de l'application
  (`ApplicationWeb._rattacher_orphelins`) : la vraie base est rattachée
  au premier lancement, sans action de l'utilisateurice — verify: test
  web `TestMigrationAutomatiqueOrphelins` + lancement réel (0 orphelin
  restant, `suivi_activite` intact)

## 11. Vérifications globales de l'amendement

- [x] 11.1 `.venv/bin/python -m unittest discover -s tests` — tous les
  tests passent, KPI non modifiés
- [x] 11.2 `.venv/bin/pycodestyle src/ tests/` — PEP 8 sur les fichiers
  modifiés
- [x] 11.3 Documentation : `documentation/technique/architecture.md`
  (état/fermeture, paramètre), `documentation/utilisateur/saisie-suivi.md`
  (refonte écran, + Dossier, filtres avancés) — verify: cohérent avec design
- [x] 11.4 Re-synchroniser `openspec/specs/contacts-dossiers/spec.md`
  depuis le delta amendé — verify: requirements identiques
- [x] 11.5 Test manuel : + Dossier (personne nouvelle/existante), ghost,
  réouverture, surbrillance 7 jours, badge 30 jours, bandeau d'alertes et
  ses deux vues, filtres avancés, pagination, clic dossier —
  verify: parcours complet sans bug

---

## 12. Amendement : disjonction des signaux d'inactivité

Un dossier candidat au ghosting ne porte jamais le signal « sans
mouvement » (règle R8 du test manuel).

- [x] 12.1 Exclure les candidats au ghosting du signal « sans
  mouvement » : surbrillance des cartes (`_marquer_signaux`), décompte
  du bandeau (`compter_alertes`), vue filtrée (`_filtrer_cartes`) —
  verify: `tests/test_bdd.py`, `tests/test_web.py`
- [x] 12.2 Mettre à jour la documentation technique et utilisateur
  (`architecture.md`, `saisie-suivi.md`) — verify: cohérent avec design
- [x] 12.3 Re-synchroniser `openspec/specs/contacts-dossiers/spec.md`
  depuis le delta amendé — verify: requirements identiques
