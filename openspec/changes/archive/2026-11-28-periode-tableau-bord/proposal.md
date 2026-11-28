# Proposal: Appliquer les filtres de période sans sélectionner d'indicateur

## Why

Sur l'écran `/kpi`, le formulaire de filtres contient un sélecteur « Indicateur » portant l'attribut HTML `required` :

```html
<select id="indicateur" name="indicateur" required>
  <option value="">— Choisir un indicateur —</option>
  ...
</select>
```

Conséquence : quand l'utilisatrice change uniquement la période (par exemple « 2025/01 » → « 2026/12 ») et clique sur « Appliquer les filtres » **sans** choisir d'indicateur, le navigateur bloque la soumission du formulaire avec le message « Veuillez sélectionner un élément dans la liste ». Il est donc impossible d'appliquer une période au tableau de bord (les indicateurs miniatures) sans passer par la sélection d'un indicateur.

Or le comportement attendu est clair : le tableau de bord affiché par défaut sur `/kpi` (quand aucun indicateur n'est sélectionné) doit être **recalculé sur la période filtrée**. Côté serveur, ce comportement existe déjà — `page_kpi` construit `_tableau_de_bord` dès que `indicateur` est vide, en respectant les paramètres de période de l'URL. Seul le `required` du sélecteur empêche d'y parvenir.

## What Changes

- **Modifié** : `src/kpi/web/gabarits/kpi.html` — supprimer l'attribut `required` du sélecteur `indicateur`. L'option vide « — Choisir un indicateur — » reste la valeur par défaut et signifie « afficher le tableau de bord ».
- **Aucun changement serveur** : `page_kpi` dans `src/kpi/web/routes.py` gère déjà le cas `indicateur` vide (construction du tableau de bord filtré par période).
- **Nouveau** : tests dans `tests/test_web.py` couvrant la soumission du formulaire sans indicateur (GET `/kpi?annee_debut=...&mois_debut=...&annee_fin=...&mois_fin=...` sans `indicateur` → tableau de bord recalculé sur la période).

### Hors périmètre

- Pas de changement du comportement quand un indicateur **est** sélectionné (les filtres de période s'appliquent déjà à la page détaillée).
- Pas de mémorisation des filtres ni de changement de la période par défaut (12 mois glissants).
- Pas de modification du schéma SQLite ni du moteur de calcul des indicateurs.

## Hypothèses enregistrées

- L'option vide du sélecteur « — Choisir un indicateur — » conserve son sens actuel : afficher le tableau de bord synthétique (indicateurs miniatures) sur la période filtrée.
- La page de détail d'un indicateur reste accessible en sélectionnant explicitement l'indicateur dans la liste (la carte du tableau de bord est un lien vers cette page avec les filtres conservés).
