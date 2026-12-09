# Proposal

## Why

La page « Listes » gère aujourd'hui les prestations comme des valeurs
fusionnées « Nom — Détail » (héritage du change 98) : un seul champ
texte pour ajouter, une seule ligne par couple, impossible de corriger
un nom ou un détail sans ressaisir le couple entier ni de voir d'un
coup d'œil les valeurs disponibles. L'utilisatrice veut retrouver la
décomposition naturelle d'une prestation — un « Nom » (ex. Séance) et
un « Détail » (ex. Famille) — et, comme pour chaque autre liste, une
valeur « non défini » protégée dans les Détails.

## What Changes

- La page « Listes » remplace la liste unique « Prestations
  (nom — détail) » par **deux listes séparées** :
  - **Noms de prestation** : noms distincts des couples actifs
    (ex. Mariage, Séance). Ajouter un nom crée la prestation sans
    détail ; renommer un nom le corrige dans tous les couples qui le
    portent ; retirer un nom retire toutes les prestations le portant
    (refusé si l'une est utilisée) ;
  - **Détails de prestation** : détails distincts des couples actifs
    (ex. Famille, Grossesse), complétés par la valeur obligatoire
    « **non défini** » qui représente l'absence de détail.
    Renommer un détail le corrige dans tous les couples ; retirer un
    détail retire toutes les prestations le portant (refusé si l'une
    est utilisée).
- La valeur « non défini » des Détails est **non supprimable** :
  toujours présente, badge « obligatoire », bouton « Retirer » grisé,
  retrait refusé même par requête forgée.
- Le formulaire d'ajout du bloc prestation est **décomposé en deux
  champs** — « Nom » (requis) et « Détail » (optionnel) — au lieu du
  champ unique « Nom — Détail » : ajouter (« Séance », « Grossesse »)
  crée cette prestation, ajouter (« Mariage », vide) crée la
  prestation sans détail.
- Les déroulantes « Détail » des formulaires de dossier (création et
  modification) proposent « non défini » à la place de l'option vide :
  choisir « non défini » revient à ne pas définir de détail.
- **BREAKING** (usage local uniquement) : le libellé fusionné
  « Nom — Détail » n'est plus accepté dans le champ d'ajout de la page
  « Listes » ; la table `prestation` conserve en revanche son modèle de
  couples (nom, détail) — aucun changement de schéma, aucune migration.

## Capabilities

### New Capabilities

(aucune)

### Modified Capabilities

- `gestion-listes` : la page « Listes » présente deux listes séparées
  (noms, détails) au lieu des couples fusionnés ; renommage et retrait
  s'appliquent à la valeur (nom ou détail) dans tous les couples la
  portant ; l'ajout se fait en deux champs.
- `valeurs-obligatoires` : le détail « non défini » est une valeur
  obligatoire, non supprimable, représentant l'absence de détail ;
  il n'est pas renommable (il n'est pas une ligne du référentiel mais
  l'état « sans détail » des couples).
- `contacts-dossiers` : les déroulantes « Détail » des formulaires de
  dossier proposent « non défini » (équivalent de l'absence de détail).

## Impact

- `src/kpi/bdd/modeles.py` (`ReferentielRepository`) : énumération des
  noms et des détails distincts, compteurs d'utilisation par nom et par
  détail, renommage et retrait propagés aux couples concernés.
- `src/kpi/bdd/obligatoires.py` : protection du détail « non défini »
  (pseudo-valeur d'absence, sans ligne dédiée).
- `src/kpi/web/routes.py` : page « Listes » (deux listes, ajout en deux
  champs), renommage/retrait propagés, déroulante « Détail » des
  formulaires de dossier.
- `src/kpi/web/gabarits/listes.html`, `nouveau_dossier.html`,
  `modifier_dossier.html` : rendu des deux listes, formulaire d'ajout
  décomposé, option « non défini ».
- Tests : `tests/test_bdd.py` (repository), `tests/test_web.py` (page
  Listes, formulaires de dossier).
- Documentation utilisateur et technique à mettre à jour (page
  « Listes », déroulantes de détail).
- Aucun changement de schéma SQLite, aucune migration de données.
