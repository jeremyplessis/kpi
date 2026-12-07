# Tasks

## 1. Dérivation serveur de l'état déplié

- [x] 1.1 Dans `page_evenements` (`src/kpi/web/routes.py`), dériver
  `_filtres_avances` : `True` si `filtres_avances=1` **ou** si au moins
  un champ du tuple `FILTRES_AVANCES` est non vide dans les paramètres
  d'URL ; vérification : test HTTP `GET /?filtre_statut=client` renvoie
  la zone sans classe `cache` (nouveau test).
- [x] 1.2 Ajouter les tests dans `tests/test_web.py` (classe des filtres
  de la liste des dossiers) : (a) `GET /?filtre_statut=client` affiche
  la zone dépliée avec `value="client"` conservé ;
  (b) `GET /?filtre_personne=alice` (filtre de base seul) laisse la
  zone repliée ; vérification : `.venv/bin/python -m unittest
  tests.test_web -v` passe.

## 2. Conservation de l'état à la soumission (« Filtrer »)

- [x] 2.1 Dans le script de `evenements.html`, ajouter un écouteur
  `submit` sur le formulaire : retirer tout champ caché
  `filtres_avances` existant puis, si la zone est dépliée, en ajouter
  un avec la valeur `1` ; vérification : après dépliage, un clic sur
  « Filtrer » recharge la page avec `filtres_avances=1` dans l'URL et
  la zone visible.
- [x] 2.2 Ajouter un test du comportement de repliement conservé :
  `GET /?filtre_personne=alice` (soumission depuis zone repliée)
  laisse la classe `filtres-avances cache` ; vérification : suite
  `tests.test_web` au vert.
- [x] 2.3 Au repliage (bouton « Filtres avancés »), retirer du
  formulaire tous les champs de filtres avancés avant la soumission :
  la zone est masquée et les valeurs effacées ; vérification : test
  manuel (comportement JS) + suite `tests.test_web` sans régression.

## 3. Documentation

- [x] 3.1 Vérifier et compléter la documentation utilisateur
  (`documentation/utilisateur/saisie-suivi.md` ou guide de la liste
  des dossiers) : décrire que les filtres avancés restent visibles
  après « Filtrer » et se déploient dès qu'un filtre avancé est actif ;
  vérification : lecture du paragraphe mis à jour.
- [x] 3.2 Lancer la suite complète des tests du projet
  (`.venv/bin/python -m unittest discover -s tests`) et
  `.venv/bin/pycodestyle src/ tests/` ; vérification : zéro échec,
  zéro avertissement de style.

## Workflow follow-up

- Commit `feat`/`fix` de l'implémentation, archivage du change,
  CHANGELOG, push et merge request selon la skill traiter-demande.
