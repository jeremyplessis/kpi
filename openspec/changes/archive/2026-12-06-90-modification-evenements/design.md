# Design: Formulaire de saisie en pleine largeur

## Contexte

Le gabarit `saisie.html` sert trois écrans : l'ajout d'un événement
(`page_saisie`, route `/evenements`), la correction d'un événement
(`page_modifier`, route `/evenements/{id}/modifier`) et le
ré-affichage du formulaire en cas d'erreur de validation (statut 400).
Avant la refonte des dossiers (demande D2, R1-R8), il était organisé
en deux colonnes : `.disposition` définissait une grille CSS
`minmax(300px, 4fr) minmax(0, 10fr)` avec le formulaire dans
`.colonne-saisie` et la liste des événements dans `.colonne-liste`.
La refonte a retiré la liste de cet écran mais laissé la grille :
le formulaire occupe donc seul la colonne étroite, et le vide de la
colonne liste ne se voit pas moins.

Un grep sur les gabarits confirme que `.disposition`,
`.colonne-saisie` et `.colonne-liste` ne sont plus utilisés que par
`saisie.html` (et par les règles CSS de `base.html`) ; aucun autre
gabarit ni test ne dépend de ces classes. Le conteneur général
(`.conteneur`) limite déjà la largeur à 1240 px, et la grille de
champs `.grille` (`repeat(auto-fit, minmax(210px, 1fr))`) s'adapte
toute seule à la largeur disponible.

## Décisions

### D1 — Retirer les habillages obsolètes plutôt que les surcharger

Deux options se présentaient :

1. ajouter une classe modificatrice (ex. `.disposition.pleine-largeur
   { grid-template-columns: 1fr; }`) pour étaler la grille ;
2. supprimer les `<div>` `disposition` et `colonne-saisie` de
   `saisie.html` et nettoyer le CSS mort de `base.html`.

La seconde est retenue : la disposition à deux colonnes n'a plus de
raison d'être puisque la liste a quitté cet écran. Garder des
habillages vides (option 1) laisserait du CSS mort et un emboîtement
de `<div>` inutile. Le contenu de `saisie.html` (bandeaux, carte,
formulaire) devient enfant direct du conteneur de page, comme les
autres écrans (`evenements.html`, `dossier_detail.html`), ce qui
rétablit la cohérence de la structure HTML entre écrans.

### D2 — Périmètre : tout l'écran de saisie, pas seulement la modification

La demande nomme l'écran de modification, mais le gabarit est
partagé avec l'écran « Nouvel événement » et le ré-affichage en
erreur. La pleine largeur est validée par l'utilisatrice pour
l'ensemble de ces écrans : même gabarit, même traitement. Une
condition Jinja2 pour n'élargir que la modification créerait deux
mises en page pour un formulaire identique, sans bénéfice.

### D3 — La carte du formulaire garde son style, sans marge spéciale

`.colonne-saisie > .carte { margin-bottom: 0; }` disparaît avec le
nettoyage ; la carte retrouve la marge basse standard (`.carte`,
1.5rem), sans effet visible puisqu'elle est le dernier élément de la
page. Aucune règle de remplacement n'est nécessaire. Le nettoyage
couvre aussi la règle média `@media (max-width: 1100px)` portant sur
`.disposition` (devenue inopérante) — les grilles `.grille`
`auto-fit` assurent déjà la repli mobile.

### D4 — Garde-fou par test de rendu

Les classes CSS ne se testent pas directement par unittest, mais le
test web peut vérifier que le rendu de `saisie.html` ne contient
plus `class="disposition"` ni `colonne-saisie`. Un test existant sur
l'écran de modification vérifie déjà le titre « Modifier un
événement » ; on y ajoute les assertions anti-régression (absence
des habillages obsolètes) pour les deux écrans (ajout, modification).

## Approche de mise en œuvre

1. `saisie.html` : retirer les deux `<div>` d'ouverture et leurs
   fermetures ; le contenu devient enfant direct de `{% block contenu %}`.
2. `base.html` : supprimer les règles `.disposition`,
   `.disposition.sans-formulaire`, `.colonne-saisie`, `.colonne-liste`
   et la ligne `.disposition` du `@media (max-width: 1100px)`.
3. `tests/test_web.py` : étendre les tests de l'écran d'ajout et de
   l'écran de modification pour garantir l'absence des classes
   obsolètes dans le rendu.
4. Documentation : mettre à jour les guides utilisateur (saisie,
   modification) et la doc technique (écran de saisie).

## Risques et bordures

- **Aucune autre page touchée** : les classes supprimées ne sont
  référencées par aucun autre gabarit (vérifié par grep) ni par
  les tests.
- **Champs très étirés** : à 1240 px, `.grille` affiche jusqu'à
  5 colonnes de champs ; `minmax(210px, 1fr)` garde chaque champ
  lisible, et le champ commentaire (hors grille) garde sa largeur
  pleine avec redimensionnement vertical. Aucun plafond
  supplémentaire n'est introduit : la demande vise la lisibilité,
  pas une mise en page contrainte.
- **Accessibilité** : la structure du formulaire (`label`/`input`,
  `fieldset`/`legend`) est inchangée.
