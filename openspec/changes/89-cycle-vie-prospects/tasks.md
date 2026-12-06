# Tasks: cycle de vie des prospects — passage automatique en « client »

## 1. Repository (src/kpi/bdd/modeles.py)

- [ ] 1.1 Ajouter `DossierRepository.ACTIONS_ABOUTISSANTES = ("Confirmation", "Paiement")` et étendre `SuiviRepository._maj_fermeture_dossier` (chemins `ajouter` et `mettre_a_jour`) : l'action photographe « Paiement » ferme le dossier avec le motif « Confirmation », comme « Confirmation » — verify : tests bdd fermeture par Paiement (motif + date de fermeture) aux deux chemins
- [ ] 1.2 Ajouter `DossierRepository.est_abouti(_dossier_id) -> bool` : dossier fermé ET contenant un événement avec action photographe dans `ACTIONS_ABOUTISSANTES` (jointure sur `action`) — verify : tests bdd (abouti, fermé sans aboutissement, ouvert avec Paiement = non abouti)
- [ ] 1.3 Ajouter le crochet `SuiviRepository._maj_passage_client_dossier(_dossier_id)` appelé après `_maj_fermeture_dossier` dans `ajouter` et `mettre_a_jour` : si `est_abouti` → `enregistrer_passage_client(personne du dossier, fermeture_date)` — verify : tests bdd (passage client sans événement « client », personne déjà cliente non modifiée, dossier Ghost + Paiement ultérieur → client, dossier Refus seul → rien)
- [ ] 1.4 Modifier `DossierRepository.statut_derive` : si `personne.date_passage_client` est renseignée → « client », sinon comportement inchangé (dernier `statut_contact`) — verify : tests bdd (sticky malgré un dernier événement « prospect », prospect inchangé)
- [ ] 1.5 Ajouter `DossierRepository.reprendre_dossiers_aboutis() -> tuple[int, int]` : (1) fermer les dossiers ouverts contenant un événement aboutissant, motif « Confirmation », date du premier événement aboutissant (date puis ordre de saisie) ; (2) `enregistrer_passage_client(personne, fermeture_date)` pour chaque dossier abouti si NULL — verify : tests bdd (fermeture rétroactive + date, passage client rétroactif, idempotence sur seconde passe, dossiers Refus/Ghost sans aboutissement ignorés)

## 2. Web (src/kpi/web/routes.py)

- [ ] 2.1 Ajouter `Serveur._reprendre_cycle_vie()` appelé dans `__init__` juste après `_rattacher_orphelins()` : ouvre la base, `DossierRepository(_base).reprendre_dossiers_aboutis()`, `valider()`, `fermer()` en finally — verify : test web de démarrage sur une base existante (dossier payé fermé et personne cliente après instanciation du serveur)

## 3. Tests et vérifications

- [ ] 3.1 Étendre `tests/test_bdd.py` : fermeture par Paiement (ajout et modification), `est_abouti`, passage client par dossier abouti (direct et déjà fermé Ghost), sticky `statut_derive`, reprise rétroactive et idempotence — valeurs témoins calculées à la main dans les docstrings — verify : `.venv/bin/python -m unittest discover -s tests`
- [ ] 3.2 Étendre `tests/test_web.py` : passe de démarrage effective via l'instanciation du serveur, non-régression des étiquettes `badge-client`/`badge-prospect` — verify : `.venv/bin/python -m unittest discover -s tests`
- [ ] 3.3 `.venv/bin/pycodestyle src/ tests/` — verify : aucune erreur PEP 8

## 4. Documentation

- [ ] 4.1 Mettre à jour `documentation/utilisateur/` : cycle de vie prospect → client (passage automatique par dossier abouti, caractère définitif, « Paiement » ferme le dossier, reprise automatique au démarrage) — verify : lecture du guide
- [ ] 4.2 Mettre à jour `documentation/technique/` : règles du cycle de vie, méthode `reprendre_dossiers_aboutis`, crochet `_maj_passage_client_dossier`, `statut_derive` sticky, schéma mermaid du flux — verify : lecture de la doc technique
