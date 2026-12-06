# Tasks: Formulaire de saisie en pleine largeur

## 1. Gabarit `saisie.html`

- [ ] 1.1 Retirer les `<div class="disposition">` et
  `<div class="colonne-saisie">` (ouvertures et fermetures) pour que
  les bandeaux et la carte du formulaire deviennent enfants directs
  du bloc de contenu — verify : lecture du gabarit, structure
  identique aux autres écrans (`evenements.html`)
- [ ] 1.2 Vérifier qu'aucune autre balise n'est déséquilibrée (le
  formulaire, les `fieldset` et la carte restent intacts) — verify :
  rendu de `/evenements` et `/evenements/{id}/modifier` sans erreur
  Jinja2

## 2. Nettoyage CSS dans `base.html`

- [ ] 2.1 Supprimer les règles `.disposition`,
  `.disposition.sans-formulaire`, `.colonne-saisie, .colonne-liste`
  et `.colonne-saisie > .carte, .colonne-liste > .carte` — verify :
  `grep -rn "disposition\|colonne-" src/` ne retourne plus rien
- [ ] 2.2 Supprimer la ligne `.disposition` du bloc
  `@media (max-width: 1100px)` — verify : lecture du bloc média,
  les autres règles du bloc sont conservées

## 3. Tests

- [ ] 3.1 Étendre `tests/test_web.py` : assertions anti-régression
  sur l'écran de modification et l'écran d'ajout (le corps de la
  réponse ne contient ni `class="disposition"` ni `colonne-saisie`) —
  verify : `.venv/bin/python -m unittest discover -s tests`
- [ ] 3.2 Vérifier la non-régression des écrans existants (liste des
  dossiers, écran du dossier) — verify : suite complète
  `.venv/bin/python -m unittest discover -s tests`
- [ ] 3.3 `.venv/bin/pycodestyle src/ tests/` — verify : aucune
  erreur PEP 8

## 4. Documentation

- [ ] 4.1 Mettre à jour `documentation/utilisateur/saisie-suivi.md` :
  le formulaire (ajout comme modification) occupe toute la largeur
  de l'écran — verify : lecture du guide
- [ ] 4.2 Mettre à jour `documentation/technique/` (architecture ou
  écran de saisie) : suppression de la disposition à deux colonnes,
  structure du gabarit `saisie.html` — verify : lecture de la doc
