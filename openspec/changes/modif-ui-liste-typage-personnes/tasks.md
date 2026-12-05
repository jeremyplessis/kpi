# Tasks: Étiquettes colorées pour le type de personne (client / prospect)

## 1. CSS de la charte

- [x] 1.1 Ajouter `.badge-prospect` et `.badge-client` dans le `<style>` de `src/kpi/web/gabarits/base.html`, couleurs exclusivement de la palette (prospect : fond #F1E3A1, bord #DAB941, texte #353F38 ; client : fond #E8E6D0, bord #ABA857, texte #475836) — verify : lecture du CSS, couleurs comparées à la palette de `charte-graphique`
- [x] 1.2 Conserver le style `.badge` générique pour le cas « statut inconnu » — verify : aucune classe de couleur ajoutée au badge neutre

## 2. Filtre Jinja2 `classe_statut`

- [x] 2.1 Ajouter le filtre `classe_statut` dans `src/kpi/web/routes.py` (même mécanisme que `date_fr`) : `"client"` → `badge badge-client`, `"prospect"` → `badge badge-prospect`, autre/None → `badge`, comparaison insensible à la casse — verify : test unitaire du filtre ou test web via le rendu

## 3. Gabarits

- [x] 3.1 `evenements.html` : remplacer le texte `carte-statut` par un badge filtré `classe_statut`, libellé `{{ _carte.statut or "statut inconnu" }}` — verify : `tests/test_web.py` (badge-prospect et badge-client présents sur la page « / »)
- [x] 3.2 `dossier_detail.html` : remplacer le texte brut « — statut » de l'en-tête par le badge du statut, placé à côté de `badge-etat` — verify : test de l'écran du dossier
- [x] 3.3 Cas statut inconnu : étiquette neutre avec libellé « statut inconnu » sur les deux écrans — verify : test web avec personne sans événement

## 4. Tests et vérifications

- [x] 4.1 Étendre `tests/test_web.py` : badges dans la liste (`TestListeDossiers`), badges dans l'écran du dossier (`TestEcranDossier`), statut inconnu, non-régression de `test_carte_complete_et_cliquable` — verify : `.venv/bin/python -m unittest discover -s tests`
- [x] 4.2 `.venv/bin/pycodestyle src/ tests/` — verify : aucune erreur PEP 8

## 5. Documentation

- [x] 5.1 Mettre à jour `documentation/utilisateur/` (guide des dossiers/événements) : signification des étiquettes client/prospect et de leurs couleurs — verify : lecture du guide
- [x] 5.2 Mettre à jour `documentation/technique/` (architecture ou écran dossiers) : filtre `classe_statut`, classes CSS, palette utilisée — verify : lecture de la doc technique
