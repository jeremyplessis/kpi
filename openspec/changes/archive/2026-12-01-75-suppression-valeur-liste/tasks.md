# Tasks: Interdire le retrait d'une valeur de liste utilisée (D75)

## 1. Garde-fou repository

- [x] 1.1 Ajouter `ValeurUtiliseeError` dans `src/kpi/bdd/modeles.py` — verify: `tests/test_bdd.py`
- [x] 1.2 `ReferentielRepository.retirer()` : compter les utilisations, lever `ValeurUtiliseeError` si > 0 — verify: `tests/test_bdd.py` (levée + base inchangée)
- [x] 1.3 Tests BDD : `compter_utilisation` sur `canal` (2 colonnes) et `action` (2 colonnes), retrait refusé si utilisé, autorisé sinon

## 2. Route web

- [x] 2.1 `retirer_valeur_liste()` : refuser avec message d'erreur si `compter_utilisation > 0`, ne rien écrire — verify: `tests/test_web.py`
- [x] 2.2 `_rediriger_vers_listes(message, erreur=False)` : supporter le paramètre `erreur=1` dans l'URL — verify: `tests/test_web.py`
- [x] 2.3 `page_listes()` : lire `erreur` et passer `message_erreur` au template — verify: `tests/test_web.py`

## 3. Template

- [x] 3.1 `listes.html` : bandeau `bandeau-erreur` pour `message_erreur` — verify: `tests/test_web.py`
- [x] 3.2 `listes.html` : bouton « Retirer » `disabled` + `title` quand `utilisation > 0` — verify: `tests/test_web.py`
- [x] 3.3 `listes.html` : texte d'aide mis à jour (retrait impossible si utilisée)

## 4. Tests web

- [x] 4.1 Modifier `test_retrait_de_valeur_utilisee` : le retrait de « mail » est refusé, message d'erreur, valeur toujours présente
- [x] 4.2 Modifier `test_rajout_reactive_une_valeur_retiree` : utiliser une valeur non utilisée
- [x] 4.3 Nouveau test : retrait d'une valeur non utilisée fonctionne
- [x] 4.4 Nouveau test : le bouton Retirer d'une valeur utilisée est `disabled` dans le HTML

## 5. Vérifications globales

- [x] 5.1 `.venv/bin/python -m unittest discover -s tests` — tous les tests passent
- [x] 5.2 `.venv/bin/pycodestyle src/ tests/` — PEP 8 respecté
