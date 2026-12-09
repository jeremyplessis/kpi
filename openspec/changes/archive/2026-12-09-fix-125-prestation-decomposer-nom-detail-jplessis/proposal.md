# Proposal

## Why

La page « Listes » gère aujourd'hui les prestations comme des valeurs
fusionnées « Nom — Détail » (héritage du change 98) : un seul champ
texte pour ajouter, un seul champ pour renommer, une colonne unique
pour lire. L'utilisatrice veut retrouver la décomposition naturelle
d'une prestation — un « Nom » (ex. Séance) et un « Détail » (ex.
Famille) — dans la gestion comme à la sélection, et, comme pour chaque
autre liste, une valeur « non défini » protégée pour l'absence de
détail.

## What Changes

- La page « Listes » remplace la liste « Prestations (nom — détail) »
  par une section **« Prestations »** décomposée en colonnes :
  - une ligne par prestation, colonnes **« Nom »**, **« Détails »** —
    qui affiche « non défini » quand la prestation n'a pas de détail —
    et **« Utilisée par »** (événements + dossiers) ;
  - une **icône ✏️ par ligne** pour corriger le nom **et** le détail de
    la prestation sélectionnée, cette ligne seulement ;
  - un bouton **« Retirer » par ligne**, refusé si la prestation est
    utilisée par au moins un événement ou un dossier ; la prestation
    obligatoire « non définie » reste protégée ;
  - le formulaire d'**ajout en deux champs** — « Nom » (requis) et
    « Détail » (optionnel) — remplace le champ unique fusionné.
- La valeur « non défini » des détails est **non supprimable** :
  toujours affichée dans la colonne « Détails » des prestations sans
  détail, proposée par le formulaire de correction, jamais renommée,
  jamais retirée.
- Les formulaires de dossier (création « + Dossier » et modification)
  proposent **une seule déroulante « Prestation »** : chaque prestation
  y porte un libellé calculé — « Nom — Détails » si les deux sont
  définis, « Nom » seul sinon. Les deux déroulantes séparées
  « Nom » et « Détail » disparaissent.
- **BREAKING** (usage local uniquement) : le libellé fusionné
  « Nom — Détail » n'est plus accepté dans le champ d'ajout de la page
  « Listes » ; la table `prestation` conserve en revanche son modèle de
  couples (nom, détail) — aucun changement de schéma, aucune migration.

## Capabilities

### New Capabilities

(aucune)

### Modified Capabilities

- `gestion-listes` : la page « Listes » présente une section
  « Prestations » en colonnes décomposées (nom, détails, utilisation) ;
  la correction porte sur le nom et le détail de la prestation
  sélectionnée ; le retrait est refusé pour une prestation utilisée ;
  l'ajout se fait en deux champs.
- `valeurs-obligatoires` : le détail « non défini » est une valeur
  obligatoire, non supprimable, représentant l'absence de détail ;
  il n'est pas renommable (il n'est pas une ligne du référentiel mais
  l'état « sans détail » des couples).
- `contacts-dossiers` : les formulaires de dossier proposent une seule
  déroulante de prestations avec libellé calculé (« Nom — Détails » ou
  « Nom » seul).

## Impact

- `src/kpi/bdd/modeles.py` (`ReferentielRepository`) : énumération des
  prestations actives (nom, détail), correction d'une prestation
  (nom et détail), retrait d'une prestation avec garde-fous, ajout en
  deux champs ; retrait des méthodes de gestion par nom ou par détail
  devenues inutiles.
- `src/kpi/web/routes.py` : page « Listes » (section Prestations en
  colonnes), correction et retrait par prestation, déroulante unique
  des prestations sur les formulaires de dossier.
- `src/kpi/web/gabarits/listes.html`, `nouveau_dossier.html`,
  `modifier_dossier.html` : table en colonnes avec ✏️ et « Retirer »
  par ligne, ajout en deux champs, déroulante unique de prestations.
- Tests : `tests/test_bdd.py` (repository), `tests/test_web.py` (page
  Listes, formulaires de dossier).
- Documentation utilisateur et technique à mettre à jour (page
  « Listes », déroulante des prestations), pages HTML régénérées.
- Aucun changement de schéma SQLite, aucune migration de données.
