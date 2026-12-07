# Tasks

## 1. Tests du retour contextuel (écrits d'abord)

- [ ] 1.1 Ajouter dans `tests/test_web.py` un test « Fermer » en
  modification : ouvrir `/evenements/<id>/modifier` d'un événement rattaché
  à un dossier et vérifier que le rendu contient un lien
  `href="/dossier/<id>"` pour « Fermer » (et « Tout effacer »).
  Vérification : le test échoue avant correction (lien `/`), passe après.
- [ ] 1.2 Ajouter un test de conservation après erreur : POST invalide
  sur `/evenements/<id>/modifier` (ex. date vide) et vérifier que le
  formulaire réaffiché (400) conserve le lien « Fermer » vers
  `/dossier/<id>`. Vérification : échec avant correction, succès après.
- [ ] 1.3 Ajouter un test de repli : événement sans dossier → « Fermer »
  pointe vers `/`. Et un test de non-régression de l'ajout :
  `/evenements/nouveau?dossier=<id>` → « Fermer » vers `/dossier/<id>`,
  `/evenements/nouveau` → « Fermer » vers `/`. Vérification :
  `python -m unittest tests.test_web` au vert.

## 2. Implémentation

- [ ] 2.1 Dans `page_modifier` (`src/kpi/web/routes.py`) : charger le
  dossier de l'événement (`DossierRepository.obtenir`) quand
  `_evenement.dossier_id` est renseigné et le poser dans le contexte
  sous `dossier_actif` (sinon, ne pas définir la clé). Vérification :
  test 1.1 au vert.
- [ ] 2.2 Dans `_reafficher_formulaire` : même logique quand
  `_identifiant` est fourni (l'événement est déjà chargé par
  `modifier_evenement`, son `dossier_id` transite par
  `_valeurs["dossier"]`). Vérification : test 1.2 au vert.
- [ ] 2.3 Vérifier que le POST de modification conserve le `dossier_id`
  stocké (105) et qu'aucun champ caché `dossier` n'apparaît sur l'écran
  de modification (le gabarit le rend seulement si `identifiant` n'est
  pas défini). Vérification : test existant de non-régression 105 +
  lecture du rendu dans le test 1.1.

## 3. Suites et documentation

- [ ] 3.1 Lancer la suite complète :
  `.venv/bin/python -m unittest discover -s tests` et
  `.venv/bin/pycodestyle src/ tests/`. Vérification : 0 échec, 0 erreur
  de style.
- [ ] 3.2 Mettre à jour `documentation/utilisateur/saisie-suivi.md` :
  documenter que « Fermer » (et « Tout effacer ») du formulaire de
  modification ramène à la liste des événements du dossier, avec repli
  sur la liste des dossiers si l'événement n'a pas de dossier.
  Vérification : le guide décrit le comportement des deux liens.

## Workflow follow-up

- Commit de la spécification puis de l'implémentation (skill
  `redaction-commit`), test manuel par l'utilisatrice, archivage du
  change (skill `openspec-archive-change`), mise à jour du
  `CHANGELOG.md` (skill `redaction-changelog`) — voir le workflow
  `traiter-demande`.
