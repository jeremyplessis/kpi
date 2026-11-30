# Tasks: Hygiène de la saisie du suivi (D1)

## 1. Index sur les colonnes de filtre (R1)

- [ ] 1.1 Ajouter les 8 `CREATE INDEX IF NOT EXISTS` dans `SCHEMA` (`src/kpi/bdd/connexion.py`) — verify: réouverture de la base, `PRAGMA index_list(suivi_activite)` montre les index
- [ ] 1.2 Test : base existante sans index → ouverture → index présents et idempotents — verify: `tests/test_bdd.py`

## 2. Liste fermée pour `action` à la saisie web (S2)

- [ ] 2.1 Ajouter la validation « valeur active du référentiel » pour `action_public` et `action_photographe` dans `enregistrer_evenement` / `modifier_evenement` (`src/kpi/web/routes.py`) — verify: soumission avec action inconnue → formulaire réaffiché + message, rien d'enregistré
- [ ] 2.2 Vérifier que l'import Excel (`outils/import_initial.py`) utilise toujours `obtenir_ou_creer` — verify: `tests/test_import_excel.py` passe
- [ ] 2.3 Identifier les valeurs one-shot de `action` (utilisées par ≤ 1 événement) et les retirer (`actif = 0`) via l'écran Listes ou un script documenté — verify: `SELECT nom FROM action WHERE actif=0` contient « rdv programmé 20/02 », « Ghost » ; les événements concernés affichent toujours la valeur
- [ ] 2.4 Tests : saisie action connue OK, action inconnue refusée, action retirée refusée, import crée la valeur — verify: `tests/test_web.py`

## 3. Pré-remplissage du formulaire (S1)

- [ ] 3.1 Ajouter `SuiviRepository.dernier_evenement_personne(personne_id)` (`src/kpi/bdd/modeles.py`) — verify: retourne le dernier événement par (date, ordre_saisie)
- [ ] 3.2 Dans `page_saisie`, si `?personne=` est présent, pré-remplir statut/prestation/détail/canal/provenance depuis ce dernier événement — verify: `tests/test_web.py` (GET `/saisie?personne=...`)
- [ ] 3.3 Template `saisie.html` : utiliser les valeurs par défaut passées dans le contexte — verify: rendu HTML contient les valeurs

## 4. Détection de doublons personne (S3)

- [ ] 4.1 Ajouter `PersonneRepository.normaliser_nom()` et `trouver_par_nom_normalise()` (`src/kpi/bdd/modeles.py`) — verify: `tests/test_bdd.py` (casse/accents/espaces)
- [ ] 4.2 Dans `enregistrer_evenement`, réutiliser la personne existante si le nom normalisé correspond, avec message informatif dans la redirection — verify: `tests/test_web.py` (aucune nouvelle personne créée)
- [ ] 4.3 Test : « justine têtu » → rattaché à « Justine Têtu » — verify: test passe

## 5. Spécification et vérifications globales

- [ ] 5.1 Créer la capability `openspec/specs/saisie-suivi/spec.md` (sync depuis le delta de ce change) — verify: `openspec` cohérent
- [ ] 5.2 `.venv/bin/python -m unittest discover -s tests` — tous les tests passent
- [ ] 5.3 `.venv/bin/pycodestyle src/ tests/` — PEP 8 respecté
