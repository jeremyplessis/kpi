# Tasks: Onglet « Dossiers » et code couleur des statuts

## 1. Filtre Jinja `classe_etat_dossier`

- [x] 1.1 Ajouter le filtre `classe_etat_dossier(_carte: dict) -> str` dans `src/kpi/web/routes.py` (même mécanisme que `classe_statut`) : priorité ghosté (`ferme` + `etat == "Ghost"`) > fermé (`ferme`) > `candidat_ghost` > `sans_mouvement` > en cours, clés manquantes → `carte-en-cours` — verify : test unitaire du filtre ou test web via le rendu
- [x] 1.2 Enregistrer le filtre dans `Serveur._construire_application()` à côté de `classe_statut` — verify : le gabarit l'utilise sans erreur

## 2. CSS de la charte

- [x] 2.1 Remplacer dans le `<style>` de `src/kpi/web/gabarits/base.html` les classes `a.carte-dossier.sans-mouvement`, `.candidat-ghost`, `.entete-dossier.sans-mouvement`, `.badge-ghost`, `.badge-sans-mouvement` par les classes et couleurs de la palette : `carte-en-cours` (liseré #ABA857, fond #E8E6D0), `carte-sans-mouvement` (liseré #92AFA6, fond #E3E8E3), `carte-candidat-ghost` (liseré #DAB941, fond #F1E3A1), `carte-ferme` (liseré #B4B6B1, fond #EAE6DC, texte #757B74), `carte-ghoste` (liseré #DAB941, fond #F1EAC9) — verify : lecture du CSS, aucune couleur hors palette (#d97706, #fffbeb, #dc2626, #fef2f2) ne subsiste
- [x] 2.2 Recolorer les badges `badge-ghost` et `badge-sans-mouvement` dans la palette (jaune #DAB941 / #F1E3A1 pour le candidat au ghosting, bleu #92AFA6 / #E3E8E3 pour le sans mouvement), texte sapin #353F38 — verify : lecture du CSS

## 3. Renommage de l'onglet

- [x] 3.1 Dans `src/kpi/web/gabarits/base.html`, remplacer le libellé « Evénements » du lien de navigation par « Dossiers » (lien, routes et `onglet_actif` inchangés) — verify : test web vérifiant le nouveau libellé et l'absence de l'ancien

## 4. Gabarits

- [x] 4.1 `evenements.html` : appliquer `class="carte-dossier {{ _carte | classe_etat_dossier }}"` sur chaque carte, supprimer les anciennes conditions `candidat-ghost`/`sans-mouvement` en attribut class — verify : test web (classes attendues selon le statut)
- [x] 4.2 `dossier_detail.html` : appliquer le même code couleur au liseré de `.entete-dossier` via le filtre (carte `carte`), en conservant les badges existants recolorés — verify : test web de l'écran du dossier
- [x] 4.3 Cas d'un dossier sans signaux : carte `carte-en-cours` — verify : test web existant de non-régression (`test_carte_complete_et_cliquable` adapté)

## 5. Tests et vérifications

- [x] 5.1 Mettre à jour `tests/test_web.py` : libellé « Dossiers » de l'onglet (test existant ligne ~1923), classes des cinq statuts sur la liste, liseré de l'en-tête du dossier, absence des couleurs hors palette dans le CSS servi si vérifiable — verify : `.venv/bin/python -m unittest discover -s tests`
- [x] 5.2 `.venv/bin/pycodestyle src/ tests/` — verify : aucune erreur PEP 8

## 6. Documentation

- [x] 6.1 Mettre à jour `documentation/utilisateur/` (guide de l'écran des dossiers) : nouveau libellé de l'onglet, signification du code couleur des statuts avec tableau ou schéma — verify : lecture du guide
- [x] 6.2 Mettre à jour `documentation/technique/` : filtre `classe_etat_dossier`, classes CSS, mapping couleurs/palette — verify : lecture de la doc technique
