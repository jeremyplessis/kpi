# Proposal

## Why

Certaines valeurs des référentiels sont indispensables au bon fonctionnement de
l'application mais n'ont aujourd'hui aucune garantie de présence : sur une base
vierge, les listes déroulantes sont vides, et sur une base existante, rien
n'empêche de retirer les valeurs critiques. Or « client » et « prospect » sont
attendus par la logique de passage client et le moteur de calcul des KPI, et
chaque liste doit proposer une valeur « non définie » / « non défini » pour
exprimer l'absence de renseignement.

## What Changes

- Définir des **valeurs obligatoires** par référentiel :
  - `statut_contact` : « client », « prospect » ;
  - `prestation` : le couple (« non définie », pas de détail) ;
  - `action` : « non définie » (utilisée à la fois pour l'action contact et
    l'action photographe) ;
  - `canal` : « non défini » ;
  - `provenance` : « non définie ».
- **Création automatique** : à l'ouverture de la base, chaque valeur
  obligatoire absente est créée (et réactivée si elle avait été retirée) —
  base vierge comme base existante.
- **Retrait interdit** : ces valeurs ne peuvent pas être retirées, même
  lorsqu'elles ne sont rattachées à aucun événement ni dossier. Le bouton
  « Retirer » est désactivé dans l'interface et la route `POST /listes/retirer`
  refuse avec un message explicite ; le repository lève une erreur
  garde-fou.
- **Résolution par identité stable** : le renommage reste autorisé ; le
  moteur KPI et la logique de passage client cessent de comparer les noms en
  dur et résolvent les valeurs obligatoires par leur identité en base pour
  continuer à fonctionner après un renommage.

## Capabilities

### New Capabilities

- `valeurs-obligatoires`: valeurs de référentiel garanties présentes et
  actives à l'ouverture de la base, et impossibles à retirer (création
  automatique, protection contre le retrait, résolution stable par le moteur
  KPI).

### Modified Capabilities

- `gestion-listes`: le retrait d'une valeur obligatoire est refusé même si
  aucun événement ni dossier ne l'utilise (complément de la règle D75 : le
  bouton « Retirer » est désactivé et la route refuse avec un message dédié).

## Impact

- `src/kpi/bdd/connexion.py` : amorçage des valeurs obligatoires à
  l'ouverture de la base (schéma + migrations existants inchangés).
- `src/kpi/bdd/modeles.py` : marquage/résolution des valeurs obligatoires,
  garde-fou dans `ReferentielRepository.retirer()`, résolution par identité
  dans `PersonneRepository` (statuts) .
- `src/kpi/kpi/indicateurs.py` : remplacement des comparaisons de noms en dur
  (« prospect », « client ») par la résolution des valeurs obligatoires.
- `src/kpi/web/routes.py` : refus du retrait d'une valeur obligatoire,
  désactivation du bouton « Retirer ».
- Tests : `tests/test_bdd.py`, `tests/test_calculs_kpi.py`,
  `tests/test_web.py` ; documentation technique et utilisateur.
