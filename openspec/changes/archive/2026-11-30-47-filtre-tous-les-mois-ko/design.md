# Design: Corriger « Tous les mois » quand une année est sélectionnée

## Vue d'ensemble

Le bug est dans `_bornes_periode_resolues` (`src/kpi/web/routes.py`). La fonction résout les bornes (année, mois) effectives à partir des 4 paramètres d'URL. Quand un mois est vide, elle prend actuellement le mois min/max de toutes les données, même si l'année est renseignée.

## Décision technique

### Règle corrigée

Quand l'année est renseignée mais le mois est vide :
- mois de début → **1** (janvier)
- mois de fin → **12** (décembre)

Les bornes min/max des données ne s'appliquent que quand **l'année est également vide**.

### Code corrigé

```python
_a_d = int(_annee_debut) if _annee_debut else (
    _bornes[0][0] if _bornes else None
)
_m_d = int(_mois_debut) if _mois_debut else (
    1 if _a_d else (_bornes[0][1] if _bornes else None)
)
_a_f = int(_annee_fin) if _annee_fin else (
    _bornes[1][0] if _bornes else None
)
_m_f = int(_mois_fin) if _mois_fin else (
    12 if _a_f else (_bornes[1][1] if _bornes else None)
)
```

### Pourquoi cette règle

« Tous les mois » dans un sélecteur de mois signifie « tous les mois de l'année sélectionnée », pas « tous les mois présents dans la base ». C'est cohérent avec l'UI : le sélecteur de mois est grisé ou sans effet quand « Tous les mois » est choisi, et l'année détermine la portée.

## Points d'attention

- **Non-régression** : le cas où les 4 paramètres sont vides doit continuer à produire les bornes min/max des données (test existant `test_bornes_periode_resolues_parametres_vides`).
- **Cas année vide + mois renseigné** : inchangé (le mois est pris tel quel, l'année vient des données).
- **Base vide** : si `_bornes` est None et qu'aucune année n'est fournie, les bornes restent None (pas d'erreur).

## Fichiers impactés

| Fichier | Modification |
|---|---|
| `src/kpi/web/routes.py` | Correction de `_bornes_periode_resolues` (4 lignes) |
| `tests/test_web.py` | Nouveaux tests pour année renseignée + mois vide |
