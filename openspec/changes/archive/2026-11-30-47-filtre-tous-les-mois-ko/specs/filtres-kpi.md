# Spécification: « Tous les mois » avec année sélectionnée

## Scénario: Année de début renseignée + mois de début vide

- **WHEN** l'URL contient `annee_debut=2026&mois_debut=` (mois de début = « Tous les mois »)
- **THEN** le mois de début effectif est **1** (janvier 2026)
- **AND** tous les événements de janvier 2026 sont inclus

## Scénario: Année de fin renseignée + mois de fin vide

- **WHEN** l'URL contient `annee_fin=2026&mois_fin=` (mois de fin = « Tous les mois »)
- **THEN** le mois de fin effectif est **12** (décembre 2026)
- **AND** tous les événements de décembre 2026 sont inclus

## Scénario: Année début et fin renseignées + tous les mois vides (cas du bug)

- **WHEN** l'URL contient `annee_debut=2026&mois_debut=&annee_fin=2026&mois_fin=`
- **THEN** la période résolue est **(2026, 1) → (2026, 12)**
- **AND** tous les mois de 2026 (1 à 12) sont couverts
- **AND** aucun mois n'est exclu (contrairement au bug où seuls les mois présents dans les bornes min/max des données étaient retenus)

## Scénario: Non-régression — les 4 paramètres vides

- **WHEN** l'URL contient `annee_debut=&mois_debut=&annee_fin=&mois_fin=`
- **THEN** les bornes restent le min/max des données (comportement existant validé)
- **AND** aucun mois n'est forcé à 1 ou 12

## Scénario: Année vide + mois vide (début)

- **WHEN** l'URL contient `annee_debut=&mois_debut=`
- **THEN** le couple début est le (année, mois) minimum des événements
- **AND** ce comportement est inchangé

## Scénario: Page de détail du ghosting

- **WHEN** l'utilisatrice ouvre `/kpi/TauxGhosting?annee_debut=2026&mois_debut=&annee_fin=2026&mois_fin=`
- **THEN** la même correction s'applique : période (2026, 1) → (2026, 12)
