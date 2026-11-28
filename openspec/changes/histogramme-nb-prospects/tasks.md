# Tasks: Histogramme empilé par canal pour le nombre de prospects

## 1. Modification du template

- [ ] 1.1 Dans `src/kpi/web/gabarits/kpi.html`, bloc `NbProspects`/`NbDemandes` (~357-410) : remplacer l'agrégation `parMois[key] += value` par un regroupement par `(année/mois, canal)` — verify: le JS regroupe par canal
- [ ] 1.2 Créer un dataset Chart.js par canal avec des couleurs de la palette charte — verify: `datasets` est un tableau multiple
- [ ] 1.3 Ajouter `stacked: true` sur `scales.x` et `scales.y`, et `plugins.legend.display: true` — verify: `stacked: true` présent dans le rendu
- [ ] 1.4 Adapter le tooltip pour afficher « canal : valeur » par segment

## 2. Tests

- [ ] 2.1 Test dans `tests/test_web.py` : le rendu pour `NbProspects` contient `stacked: true` et plusieurs datasets (un par canal) — verify: `python -m unittest tests.test_web` passe
- [ ] 2.2 Test de cohérence : la somme des valeurs d'un mois = total tous canaux de l'ancien affichage
- [ ] 2.3 Non-régression : suite complète verte (`python -m unittest discover -s tests`)

## 3. Vérification manuelle

- [ ] 3.1 Lancer l'application, consulter `/kpi?indicateur=NbProspects` — verify: barres mensuelles empilées par canal, légende visible, totaux identiques à avant
