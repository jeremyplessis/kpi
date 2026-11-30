# Proposal: Valeurs par défaut des filtres = toute la plage des données

## Why

Actuellement, quand l'utilisatrice ouvre `/kpi` sans aucun paramètre de période dans l'URL, les filtres sont pré-remplis sur les **12 derniers mois glissants**. Cela masque une partie de l'historique : les données antérieures à cette fenêtre ne sont pas visibles sans action manuelle de l'utilisatrice.

L'utilisatrice souhaite que l'ouverture du tableau de bord couvre **toute la plage des données** de la base, du couple (année, mois) le plus ancien au plus récent.

## What Changes

- **Modifié** : `src/kpi/web/routes.py` — dans `page_kpi`, quand aucun des 4 paramètres de période n'est présent dans l'URL, ne plus appliquer la période par défaut des 12 mois glissants. Laisser les 4 valeurs vides, ce qui déclenche la résolution sur les bornes min/max des données (comportement déjà existant quand les 4 paramètres sont présents mais vides).
- **Modifié** : `src/kpi/web/routes.py` — idem pour `page_kpi_indicateur` (page de détail du TauxGhosting) si elle applique aussi une période par défaut.
- **Modifié** : `openspec/specs/filtres-kpi/spec.md` — mettre à jour la spécification pour refléter le nouveau comportement par défaut.
- **Modifié** : `tests/test_web.py` — mettre à jour les tests existants et ajouter des tests pour le nouveau comportement.

### Hors périmètre

- Pas de modification du template HTML (les sélecteurs affichent déjà « Toutes les années » / « Tous les mois » quand les valeurs sont vides).
- Pas de changement du schéma SQLite.
- Le comportement quand au moins un paramètre de période est présent dans l'URL reste inchangé.
