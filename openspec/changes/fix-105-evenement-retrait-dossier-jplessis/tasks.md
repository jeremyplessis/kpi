# Tasks

## 1. Écran d'ajout sans champ dossier

- [ ] 1.1 Retirer du gabarit `src/kpi/web/gabarits/saisie.html` la liste
  déroulante « Dossier » visible, son texte d'aide et l'option orpheline
  « Dossier #N » ; émettre à la place un champ caché
  `<input type="hidden" name="dossier">` uniquement quand le contexte
  existe (`valeurs.dossier` renseigné). Vérifier que le rendu des écrans
  « Nouvel événement », « Modifier un événement » et le ré-affichage après
  erreur ne contiennent plus le libellé « Dossier » ni de balise
  `<select name="dossier">` visible.
- [ ] 1.2 Dans `src/kpi/web/routes.py`, retirer l'alimentation de
  `dossiers` (appels à `DossierRepository.lister_par_personne`) de
  `page_saisie` et `page_modifier`, en conservant la lecture de
  `?dossier=N` (présélection de personne, pré-remplissage, `dossier_actif`).
  Vérifier par un test que la page « + » d'un dossier reste fonctionnelle.
- [ ] 1.3 Ajouter/mettre à jour les tests de rendu dans `tests/test_web.py` :
  absence du champ dossier sur les trois écrans (ajout, modification,
  ré-affichage après erreur), présence du champ caché depuis l'écran d'un
  dossier. Vérifier que ces tests passent.

## 2. Rattachement déterminé hors formulaire

- [ ] 2.1 Dans `src/kpi/web/routes.py` (`modifier_evenement`), écraser
  `_valeurs["dossier"]` par le `dossier_id` stocké de l'événement avant
  `_construire_evenement()`, y compris au ré-affichage après erreur : la
  correction ne change jamais le rattachement. Vérifier par un test qu'une
  modification (avec ou sans dossier stocké) conserve `dossier_id`.
- [ ] 2.2 Ajouter/mettre à jour les tests de comportement dans
  `tests/test_web.py` couvrant les scénarios des specs : ajout depuis
  l'écran d'un dossier avec action « Demande » → rattachement au dossier
  du contexte (aucun nouveau dossier) ; ajout sans contexte → règles
  automatiques inchangées ; modification d'un événement détaché → reste
  détaché. Vérifier que ces tests passent.

## 3. Documentation

- [ ] 3.1 Mettre à jour `documentation/utilisateur/saisie-suivi.md` :
  retirer le champ « Dossier » de la description du formulaire et des
  exemples, expliquer que le rattachement est automatique ou hérité de
  l'écran d'un dossier. Vérifier que la page ne mentionne plus de liste
  déroulante « Dossier » dans le formulaire d'événement.
- [ ] 3.2 Mettre à jour la documentation technique concernée
  (`documentation/technique/architecture.md` et volets liés au suivi) :
  décrire le flux formulaire sans champ dossier et l'immuabilité du
  `dossier_id` à la modification. Vérifier que la description du
  formulaire correspond au code livré.

## 4. Vérification globale

- [ ] 4.1 Lancer la suite complète de tests du projet
  (`.venv/bin/python -m unittest discover -s tests`) et
  `.venv/bin/pycodestyle src/ tests/` ; tout doit passer sans
  régression.
