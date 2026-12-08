# Tasks

## 1. Garde de suppression dans le dépôt

- [x] 1.1 Ajouter `compter_par_dossier(_dossier_id: int) -> int` à
  `SuiviRepository` (`src/kpi/bdd/modeles.py`) :
  `SELECT COUNT(*)` sur `suivi_activite WHERE dossier_id = ?`.
  Docstring avec valeur témoin.
- [x] 1.2 Modifier `SuiviRepository.supprimer` : si l'événement existe
  et appartient à un dossier dont il est le seul événement, lever un
  `ValueError` explicite (« dernier événement du dossier ») sans rien
  supprimer. Un événement sans dossier reste supprimable ; un
  identifiant inconnu lève toujours le `ValueError` existant.
- [x] 1.3 Ajouter les tests dans `tests/test_bdd.py`
  (`TestSuiviRepository` ou classe dédiée) : refus du dernier
  événement d'un dossier (l'événement existe toujours après l'appel),
  suppression possible à deux événements, suppression d'un événement
  sans dossier, identifiant inconnu. Vérifier avec
  `.venv/bin/python -m unittest tests.test_bdd`.

## 2. Interface web

- [x] 2.1 `page_supprimer` (`src/kpi/web/routes.py`) : transmettre au
  gabarit `dernier_du_dossier` (booléen : l'événement a un dossier et
  `compter_par_dossier` vaut 1).
- [x] 2.2 `confirmation_suppression.html` : si `dernier_du_dossier`,
  remplacer le formulaire par une explication (« Un dossier doit
  toujours conserver au moins un événement. Pour supprimer toute la
  trace, supprimer le dossier entier depuis son écran. ») et ne
  garder que le lien de retour contextuel existant (108). Sinon,
  comportement inchangé.
- [x] 2.3 `supprimer_evenement` (`src/kpi/web/routes.py`) : lever le
  404 sur l'inexistence **avant** d'appeler `supprimer`, puis
  traduire le refus du dépôt en redirection
  `/dossier/<id>?erreur=<message>` (l'événement n'est pas supprimé).
- [x] 2.4 `dossier_detail.html` : afficher un bandeau
  `bandeau bandeau-erreur` pour le paramètre `erreur`, sur le modèle
  de `listes.html`.
- [x] 2.5 Ajouter les tests dans `tests/test_web.py` : la confirmation
  de l'unique événement d'un dossier ne contient pas de bouton
  « Oui, supprimer » et contient l'explication ; le POST sur l'unique
  événement ne supprime rien et ramène au dossier avec le bandeau
  d'erreur ; la confirmation/suppression d'un événement d'un dossier
  à deux événements reste inchangée ; un événement sans dossier reste
  supprimable. Vérifier avec
  `.venv/bin/python -m unittest tests.test_web`.

## 3. Documentation et validation

- [x] 3.1 Mettre à jour `documentation/utilisateur/saisie-suivi.md` :
  documenter la règle et l'écran de confirmation pour le dernier
  événement d'un dossier, avec un exemple (mentionner l'issue :
  supprimer le dossier entier depuis son écran).
- [x] 3.2 Mettre à jour la documentation technique
  (`documentation/technique/`, dossier/règles métier si pertinent) :
  invariant « un dossier contient au moins un événement », endroit où
  il est appliqué (dépôt + confirmation + POST), avec un schéma
  mermaid du flux de refus.
- [x] 3.3 Lancer la suite complète des tests
  (`.venv/bin/python -m unittest discover -s tests`) et
  `.venv/bin/pycodestyle src/ tests/` : tout doit passer.

## Workflow follow-up

- Test manuel par l'utilisateurice (dossier à un seul événement →
  confirmation sans bouton ; POST forgé → bandeau d'erreur) avant
  l'archivage.
- Archiver le change puis mettre à jour le CHANGELOG (étapes 7 à 9 du
  workflow traiter-demande).
