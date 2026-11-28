# Spec Delta: Application des filtres de période sur le tableau de bord

## MODIFIED Requirements

### Requirement: Application des filtres de période sans indicateur sélectionné

- **WHEN** l'utilisatrice modifie la période (année/mois de début et/ou de fin) dans le formulaire de `/kpi` et clique sur « Appliquer les filtres » **sans** sélectionner d'indicateur (option « — Choisir un indicateur — »)
- **THEN** le formulaire est soumis sans erreur de validation navigateur (aucun attribut `required` sur le sélecteur d'indicateur)
- **AND** l'URL générée est `/kpi?annee_debut=...&mois_debut=...&annee_fin=...&mois_fin=...` (paramètre `indicateur` vide ou absent)
- **AND** le tableau de bord (indicateurs miniatures) est recalculé sur la période demandée : totaux et sparklines couvrent uniquement la période filtrée

#### Scenario: Changement de période seul (2025/01 → 2026/12)

- **WHEN** l'utilisatrice ouvre `/kpi` (période par défaut : 12 mois glissants), remplace le début par 2025/01 et la fin par 2026/12, puis clique sur « Appliquer les filtres » sans toucher au sélecteur d'indicateur
- **THEN** aucune validation navigateur ne bloque la soumission
- **AND** les cartes du tableau de bord affichent les totaux calculés sur 2025/01 → 2026/12
- **AND** les sparklines couvrent les mois de 2025/01 à 2026/12

#### Scenario: Période par défaut puis « Toutes les années »

- **WHEN** l'utilisatrice sélectionne « Toutes les années » / « Tous les mois » dans les 4 sélecteurs et clique sur « Appliquer les filtres » sans indicateur
- **THEN** le tableau de bord est recalculé sur l'intégralité de l'historique (bornes min/max des données, comportement du change bornes-annees-mois)

### Requirement: Sélection d'un indicateur toujours possible

- **WHEN** l'utilisatrice sélectionne un indicateur dans la liste puis clique sur « Appliquer les filtres »
- **THEN** le comportement est inchangé : la page détaillée de l'indicateur s'affiche, calculée sur la période filtrée, avec les filtres conservés dans l'URL

#### Scenario: Non-régression de la page détaillée

- **WHEN** l'URL est `/kpi?indicateur=TauxGhosting&annee_debut=2025&mois_debut=1&annee_fin=2026&mois_fin=12`
- **THEN** le tableau et le graphique du taux de ghosting couvrent 2025/01 → 2026/12

## ADDED Requirements

### Requirement: Le sélecteur d'indicateur n'est pas obligatoire

- **WHEN** le formulaire de filtres de `/kpi` est rendu
- **THEN** le sélecteur `indicateur` ne porte pas l'attribut HTML `required`
- **AND** son option par défaut « — Choisir un indicateur — » (valeur vide) reste sélectionnée quand aucun indicateur n'est choisi
