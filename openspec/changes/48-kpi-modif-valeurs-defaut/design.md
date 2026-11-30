# Design: Valeurs par défaut des filtres = toute la plage des données

## Vue d'ensemble

Le changement consiste à supprimer l'application de la période par défaut des 12 mois glissants quand aucun paramètre de période n'est présent dans l'URL. À la place, les 4 paramètres restent vides, ce qui déclenche la résolution existante sur les bornes min/max des événements.

## Décision technique

### Code actuel (à supprimer)

Dans `page_kpi` (`src/kpi/web/routes.py`, lignes ~517-528) :

```python
if not any(_cle in _requete.query_params for _cle in CLES_PERIODE):
    _a, _m, _af, _mf = _periode_par_defaut()
    _annee_debut = str(_a)
    _mois_debut = str(_m)
    _annee_fin = str(_af)
    _mois_fin = str(_mf)
    _annees = _annees | {_a, _af}
```

### Code corrigé

Supprimer ce bloc. Les variables `_annee_debut`, `_mois_debut`, `_annee_fin`, `_mois_fin` restent à leur valeur initiale `""` (chaîne vide), et `_bornes_periode_resolues` résout correctement sur les bornes min/max des données.

### Vérification page de détail

Vérifier si `page_kpi_indicateur` (TauxGhosting) applique aussi `_periode_par_defaut()` — si oui, appliquer la même correction.

### Pourquoi cette approche

- **Minimal** : une seule condition à supprimer, le reste du mécanisme (résolution sur bornes min/max) existe déjà et est testé.
- **Cohérent** : le comportement « aucune période dans l'URL » devient identique au comportement « 4 paramètres présents mais vides », ce qui est logique.
- **Non-régression** : le lien « Effacer les filtres » (vers `/kpi` sans paramètre) affichera désormais toute la plage des données, ce qui est le comportement attendu.

## Fichiers impactés

| Fichier | Modification |
|---|---|
| `src/kpi/web/routes.py` | Suppression du bloc de période par défaut dans `page_kpi` (et `page_kpi_indicateur` si applicable) |
| `openspec/specs/filtres-kpi/spec.md` | Mise à jour de la spec « Période par défaut » |
| `tests/test_web.py` | Mise à jour des tests de période par défaut |
