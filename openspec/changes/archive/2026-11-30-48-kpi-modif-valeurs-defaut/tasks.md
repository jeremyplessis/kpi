# Tasks: Valeurs par défaut des filtres = toute la plage des données

## 1. Modification du code

- [ ] 1.1 Supprimer le bloc de période par défaut (12 mois glissants) dans `page_kpi` (`src/kpi/web/routes.py`) — verify: `python -m unittest discover -s tests` passe
- [ ] 1.2 Vérifier si `page_kpi_indicateur` applique aussi `_periode_par_defaut()` et corriger si nécessaire — verify: tests passent
- [ ] 1.3 Vérifier que `_periode_par_defaut` n'est plus appelée nulle part (ou la supprimer si elle devient inutile) — verify: `grep -r "_periode_par_defaut" src/` ne retourne rien

## 2. Mise à jour de la spécification

- [ ] 2.1 Mettre à jour `openspec/specs/filtres-kpi/spec.md` : remplacer la requirement « Période par défaut sur 12 mois glissants » par « Toute la plage des données » — verify: fichier cohérent

## 3. Tests unitaires

- [ ] 3.1 Mettre à jour le test existant de période par défaut pour vérifier que `/kpi` sans paramètre retourne les bornes min/max des données — verify: test passe
- [ ] 3.2 Ajouter un test : `/kpi` sans paramètre avec base vide → pas d'erreur, filtres vides — verify: test passe
- [ ] 3.3 Ajouter un test : `/kpi/TauxGhosting` sans paramètre → toute la plage des données — verify: test passe
- [ ] 3.4 Vérifier la non-régression : `/kpi?annee_debut=2026` (paramètre présent) → pas de filtre par défaut — verify: test existant passe

## 4. Vérification globale

- [ ] 4.1 `.venv/bin/python -m unittest discover -s tests` — tous les tests passent
- [ ] 4.2 `.venv/bin/pycodestyle src/ tests/` — style PEP 8 respecté
