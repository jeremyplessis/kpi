# Tasks: Appliquer les filtres de période sans sélectionner d'indicateur

## 1. Correction du gabarit

- [ ] 1.1 Supprimer l'attribut `required` du `<select id="indicateur" name="indicateur">` dans `src/kpi/web/gabarits/kpi.html` — verify: `grep -n 'name="indicateur"' src/kpi/web/gabarits/kpi.html` ne montre plus `required`
- [ ] 1.2 Vérifier que l'option par défaut « — Choisir un indicateur — » (value="") est toujours la première option et reste sélectionnée quand `indicateur_selectionne` est vide

## 2. Tests de non-régression

- [ ] 2.1 Test : GET `/kpi?annee_debut=2025&mois_debut=1&annee_fin=2026&mois_fin=12` (sans `indicateur`) → statut 200 et `tableau_de_bord` non vide dans le contexte, calculé sur la période — verify: les événements utilisés couvrent 2025/01 → 2026/12
- [ ] 2.2 Test : GET `/kpi` sans aucun paramètre → 12 mois glissants + tableau de bord (non-régression du change filtres-par-defaut)
- [ ] 2.3 Test : GET `/kpi?indicateur=TauxGhosting&annee_debut=2025&mois_debut=1&annee_fin=2026&mois_fin=12` → page détaillée inchangée (non-régression)
- [ ] 2.4 Test : le gabarit rendu pour `/kpi` ne contient plus `required` sur le sélecteur `indicateur` — verify: recherche de `name="indicateur" required` dans le HTML rendu
- [ ] 2.5 Non-régression : `python -m unittest discover -s tests` — tous les tests passent

## 3. Vérification manuelle et style

- [ ] 3.1 Lancer l'application, ouvrir `/kpi`, changer la période (ex. 2025/01 → 2026/12), cliquer sur « Appliquer les filtres » sans sélectionner d'indicateur — verify: les indicateurs miniatures sont recalculés sur la nouvelle période, aucune validation navigateur ne bloque
- [ ] 3.2 Sélectionner ensuite un indicateur et appliquer — verify: la page détaillée s'affiche avec la période conservée
- [ ] 3.3 `pycodestyle src/ tests/` sans erreur — verify: style PEP 8 respecté
