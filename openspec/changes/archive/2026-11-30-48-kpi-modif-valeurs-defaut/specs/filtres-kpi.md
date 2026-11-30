# Spécification: Valeurs par défaut des filtres = toute la plage des données

## Scénario: Ouverture de /kpi sans paramètre de période

- **WHEN** l'utilisatrice ouvre `/kpi` sans **aucun** des paramètres `annee_debut`, `mois_debut`, `annee_fin`, `mois_fin` dans l'URL
- **THEN** les 4 filtres de période sont vides (« Toutes les années » / « Tous les mois »)
- **AND** la période appliquée va du couple (année, mois) **minimum** au couple (année, mois) **maximum** des événements de la base
- **AND** les indicateurs sont calculés sur cette plage complète
- **AND** la période des 12 mois glissants n'est PAS appliquée

## Scénario: Lien « Effacer les filtres »

- **WHEN** l'utilisatrice clique sur « Effacer les filtres » (lien vers `/kpi` sans paramètre)
- **THEN** la page affiche toute la plage des données (bornes min/max), pas les 12 derniers mois

## Scénario: Base vide sans paramètre de période

- **WHEN** la base ne contient aucun événement et l'URL ne contient aucun paramètre de période
- **THEN** les filtres sont vides et les indicateurs affichent « Aucune donnée disponible pour cette période »
- **AND** aucune erreur n'est levée

## Scénario: Non-régression — paramètre de période fourni

- **WHEN** l'URL contient au moins un des 4 paramètres de période
- **THEN** aucun filtre par défaut n'est appliqué (comportement inchangé)
- **AND** les paramètres fournis sont pris en compte tels quels

## Scénario: Page de détail du ghosting sans paramètre de période

- **WHEN** l'utilisatrice ouvre `/kpi/TauxGhosting` sans paramètre de période
- **THEN** la même règle s'applique : toute la plage des données, pas les 12 mois glissants
