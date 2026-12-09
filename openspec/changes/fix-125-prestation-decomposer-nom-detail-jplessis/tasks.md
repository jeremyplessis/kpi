# Tasks

## 1. Couche repository : valeurs décomposées

- [ ] 1.1 Ajouter à `ReferentielRepository` l'énumération des noms et
  des détails distincts des couples actifs (réutiliser
  `lister_noms_prestation` / `lister_details_prestation`, compléter
  les détails par la pseudo-valeur « non défini » en tête) et vérifier
  par un test `tests/test_bdd.py` que les valeurs attendues
  remontent, « non défini » comprise sur une base sans couple
- [ ] 1.2 Implémenter le compteur d'utilisation par valeur décomposée
  (somme des utilisations des couples porteurs, événements + dossiers,
  « non défini » = couples sans détail) et vérifier par des tests
  `tests/test_bdd.py` : détail utilisé par un dossier seul, nom utilisé
  par plusieurs détails, « non défini » compté sur un couple sans
  détail
- [ ] 1.3 Implémenter le renommage propagé (nom et détail, tous
  couples, refus si collision d'unicité, refus du renommage de
  « non défini ») et vérifier par des tests `tests/test_bdd.py` :
  propagation à deux couples, collision refusée base inchangée,
  « non défini » refusé
- [ ] 1.4 Implémenter le retrait propagé (désactivation de tous les
  couples actifs porteurs, refus si utilisation, refus de
  « non défini ») avec le garde-fou `ValeurUtiliseeError` et vérifier
  par des tests `tests/test_bdd.py` : retrait d'un détail non utilisé,
  retrait refusé d'un détail utilisé, retrait refusé de « non défini »
- [ ] 1.5 Implémenter l'ajout en deux champs (nom requis sans
  séparateur « — », détail optionnel, réactivation d'un couple
  retiré) et vérifier par des tests `tests/test_bdd.py` : ajout avec et
  sans détail, nom vide refusé, séparateur refusé, réactivation sans
  doublon

## 2. Page « Listes » : deux listes et ajout décomposé

- [ ] 2.1 Adapter `page_listes` (routes) : remplacer la liste
  « Prestations (nom — détail) » par « Noms de prestation » et
  « Détails de prestation » (valeurs, compteurs, badge obligatoire de
  « non défini ») et vérifier par un test `tests/test_web.py` que
  `/listes` affiche les deux listes et plus la liste fusionnée
- [ ] 2.2 Adapter `listes.html` : rendu des deux listes avec
  renommage/retrait par valeur, formulaire d'ajout à deux champs
  (nom, détail) pour le bloc prestation, bouton « Retirer » grisé de
  « non défini » et vérifier par un test `tests/test_web.py` le
  contenu HTML (libellés, badge, champs d'ajout)
- [ ] 2.3 Adapter les routes d'ajout/renommage/retrait au discriminant
  de liste (noms vs détails) avec messages d'erreur explicites
  (séparateur, collision, obligatoire) et vérifier par des tests
  `tests/test_web.py` : ajout web en deux champs, renommage propagé
  affiché après redirection, retrait web refusé d'un détail utilisé,
  retrait web refusé de « non défini » par requête forgée

## 3. Déroulante « Détail » des formulaires de dossier

- [ ] 3.1 Remplacer l'option vide de la déroulante « Détail » par
  « non défini » dans `nouveau_dossier.html` et
  `modifier_dossier.html` (première option, sélectionnée si le dossier
  courant n'a pas de détail) et vérifier par un test `tests/test_web.py`
  que l'option « non défini » est proposée et l'option vide absente
- [ ] 3.2 Normaliser côté serveur le détail « non défini » en absence
  de détail (création et modification de dossier) et vérifier par des
  tests `tests/test_web.py` : création avec « non défini » → couple
  sans détail affiché « Mariage » seul ; modification d'un détail réel
  vers « non défini » → couple sans détail ; ré-affichage après erreur
  maintient « non défini » sélectionné

## 4. Vérification de bout en bout et documentation

- [ ] 4.1 Passer les suites complètes
  (`.venv/bin/python -m unittest discover -s tests`) et
  `.venv/bin/pycodestyle src/ tests/` et corriger ce qui échoue
- [ ] 4.2 Vérifier à la main sur l'application lancée
  (`.venv/bin/kpi --sans-navigateur`) : page « Listes » (deux listes,
  ajout en deux champs, renommage d'un nom visible sur un dossier,
  retraits refusés/autorisés, « non défini » protégé), formulaires de
  dossier (« non défini » en première option, enregistrement sans
  détail)
- [ ] 4.3 Mettre à jour la documentation utilisateur
  (`documentation/utilisateur/saisie-suivi.md` ou le guide des listes)
  : deux listes de prestations, ajout en deux champs, « non défini »
  protégé, déroulante de détail, et vérifier que les exemples
  documentés correspondent à l'application
- [ ] 4.4 Mettre à jour la documentation technique
  (`documentation/technique/valeurs-obligatoires.md` et la page des
  listes) : pseudo-valeur « non défini » sans ligne en base,
  compteurs et propagation aux couples, et vérifier la cohérence avec
  `design.md`
