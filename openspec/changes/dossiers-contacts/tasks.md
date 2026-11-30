# Tasks: Modélisation des contacts et des dossiers (D2)

## 1. Migration du schéma (idempotente)

- [ ] 1.1 Ajouter la table `dossier` dans `SCHEMA` (`src/kpi/bdd/connexion.py`) — verify: `CREATE TABLE IF NOT EXISTS`, réouverture idempotente
- [ ] 1.2 Ajouter dans `_migrer_schema()` : `telephone`, `email`, `date_passage_client` sur `personne` ; `dossier_id` sur `suivi_activite` (pattern `PRAGMA table_info` comme `ordre_saisie`) — verify: `tests/test_bdd.py` (base existante migrée, réouverture idempotente)
- [ ] 1.3 Index : `idx_suivi_dossier`, `idx_dossier_personne`, index unique partiel sur `personne.telephone` — verify: `PRAGMA index_list`

## 2. Coordonnées personne (B1)

- [ ] 2.1 `PersonneRepository` : étendre `obtenir_ou_creer(nom, telephone, email)`, ajouter `definir_coordonnees()` et `obtenir()` — verify: `tests/test_bdd.py`
- [ ] 2.2 Route + template : champs téléphone/email dans `saisie.html` quand la personne est nouvelle — verify: `tests/test_web.py`
- [ ] 2.3 Unicité du téléphone : refuser la création si le téléphone existe déjà — verify: test

## 3. Table dossier et règles de rattachement (B4)

- [ ] 3.1 `DossierRepository` dans `modeles.py` : `creer()`, `ouvert_pour(personne_id)`, `lister_par_personne()` — verify: `tests/test_bdd.py`
- [ ] 3.2 `EvenementSuivi.dossier_id` (`src/kpi/suivi.py`) + `SuiviRepository.ajouter()` applique ouverture/rattachement — verify: scénario demande → dossier créé ; scénario événement suivant → rattaché
- [ ] 3.3 Route web : liste déroulante des dossiers de la personne dans `saisie.html`, pré-sélection du dossier ouvert — verify: `tests/test_web.py`
- [ ] 3.4 Clôture : un dossier avec un événement `Refus` (public) ou `Confirmation` (photographe) n'est plus « ouvert » — verify: test

## 4. Date de passage client (B5)

- [ ] 4.1 Dans `SuiviRepository.ajouter()` / `mettre_a_jour()` : si `statut_contact == "client"` et `date_passage_client IS NULL` → renseigner avec la date de l'événement — verify: `tests/test_bdd.py` (premier client daté, ultérieurs ignorés)

## 5. Spécification et vérifications globales

- [ ] 5.1 Créer la capability `openspec/specs/contacts-dossiers/spec.md` (sync depuis le delta) — verify: cohérent
- [ ] 5.2 `.venv/bin/python -m unittest discover -s tests` — tous les tests passent, non-régression des KPI existants (ils ignorent `dossier_id`)
- [ ] 5.3 `.venv/bin/pycodestyle src/ tests/` — PEP 8 respecté
- [ ] 5.4 Vérifier sur une copie de la vraie base que la migration s'applique sans perte — verify: `suivi_activite` inchangé, `dossier_id` NULL partout
