# Tasks

## 1. Couche repository : gestion par prestation

- [x] 1.1 Ajouter à `ReferentielRepository` la lecture des prestations
  actives en couples (nom, détail) pour la page « Listes » (ordre
  alphabétique, détail absent distingué) et vérifier par un test
  `tests/test_bdd.py` que les couples attendus remontent, « non
  définie » comprise
- [x] 1.2 Implémenter la correction d'une prestation (ancien couple
  vers nouveau nom + nouveau détail, ligne du couple seulement, refus
  si la prestation cible existe, « non défini » normalisé en absence
  de détail) et vérifier par des tests `tests/test_bdd.py` :
  correction des deux champs, autre couple du même nom inchangé,
  collision refusée base inchangée, correction vers « non défini »
- [x] 1.3 Implémenter le retrait d'une prestation (désactivation du
  couple, garde-fous `ValeurUtiliseeError` et `ValeurObligatoireError`)
  et vérifier par des tests `tests/test_bdd.py` : retrait d'une
  prestation inutilisée, retrait refusé d'une prestation utilisée,
  retrait refusé de « non définie »
- [x] 1.4 Conserver `ajouter_prestation` (nom requis, détail
  optionnel, séparateur « — » interdit, réactivation) avec ses tests
  `tests/test_bdd.py`, et retirer les méthodes devenues inutiles
  (comptage, renommage, retrait par nom ou par détail isolés) avec
  leurs tests

## 2. Page « Listes » : section Prestations en colonnes

- [x] 2.1 Adapter `page_listes` (routes) : remplacer la gestion des
  prestations par une section « Prestations » — une ligne par couple
  avec nom, détail (« non défini » si absent), compteur
  d'utilisation par prestation, badge obligatoire de « non définie » —
  et vérifier par un test `tests/test_web.py` que `/listes` affiche
  les colonnes et non plus les listes « Noms de prestation » /
  « Détails de prestation » ni « Prestations (nom — détail) »
- [x] 2.2 Adapter `listes.html` : table « Prestations » en colonnes
  (Nom, Détails, Utilisée par, actions), ✏️ par ligne ouvrant la
  correction (nom + détail), bouton « Retirer » par ligne (grisé si
  utilisée ou obligatoire), ajout en deux champs conservé, et
  vérifier par un test `tests/test_web.py` le contenu HTML (en-têtes
  de colonnes, libellé « non défini », champ d'ajout détail)
- [x] 2.3 Adapter les routes de gestion : correction d'une prestation
  (ancien nom/détail + nouveau nom/détail, séparateur refusé,
  « non défini » normalisé), retrait par prestation, avec messages
  explicites, et vérifier par des tests `tests/test_web.py` :
  correction affichée après redirection, collision refusée, retrait
  refusé d'une prestation utilisée, retrait refusé de « non définie »
  par requête forgée, correction vers « non défini »

## 3. Formulaires de dossier : déroulante unique des prestations

- [x] 3.1 Remplacer les deux déroulantes (nom, détail) de
  `nouveau_dossier.html` et `modifier_dossier.html` par une seule
  déroulante « Prestation » aux libellés calculés (« Nom — Détails »
  ou « Nom » seul) et vérifier par un test `tests/test_web.py` que
  les libellés attendus sont proposés et qu'aucune déroulante
  « Détail » ne subsiste
- [x] 3.2 Adapter la lecture du POST (création et modification de
  dossier) : la prestation est le libellé calculé, décomposé en
  couple côté serveur ; pré-sélection du couple courant à la
  modification ; ré-affichage après erreur ; et vérifier par des
  tests `tests/test_web.py` : création avec prestation sans détail,
  modification vers une autre prestation, pré-sélection,
  ré-affichage après erreur

## 4. Vérification de bout en bout et documentation

- [x] 4.1 Passer les suites complètes
  (`.venv/bin/python -m unittest discover -s tests`) et
  `.venv/bin/pycodestyle src/ tests/` et corriger ce qui échoue
- [x] 4.2 Vérifier à la main sur l'application lancée
  (`.venv/bin/kpi --sans-navigateur`) : page « Listes » (section
  Prestations en colonnes, ajout en deux champs, ✏️ corrigeant une
  prestation, retraits refusés/autorisés, « non définie » protégée,
  « non défini » affiché), formulaires de dossier (déroulante unique,
  libellés calculés, enregistrement du couple)
- [x] 4.3 Mettre à jour la documentation utilisateur
  (`documentation/utilisateur/saisie-suivi.md`) : section
  « Prestations » en colonnes, correction par prestation, déroulante
  unique des dossiers, « non défini », et vérifier que les exemples
  documentés correspondent à l'application
- [x] 4.4 Mettre à jour la documentation technique
  (`documentation/technique/valeurs-obligatoires.md` et
  `architecture.md`) : pseudo-valeur « non défini » sans ligne en
  base, gestion par prestation, libellés calculés des déroulantes,
  régénérer les pages HTML (`outils/generer_html.py`) et vérifier la
  cohérence avec `design.md`
