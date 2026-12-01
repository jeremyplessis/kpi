# Design: Interdire le retrait d'une valeur de liste utilisée (D75)

## Vue d'ensemble

Deux couches de protection, de la base à l'interface :

1. **Repository** (`src/kpi/bdd/modeles.py`) : `ReferentielRepository.retirer()`
   vérifie `compter_utilisation()` avant toute désactivation et lève
   `ValeurUtiliseeError` si la valeur est référencée. Aucune couche
   applicative ne peut ainsi retirer une valeur utilisée, même par erreur.
2. **Route web** (`src/kpi/web/routes.py`) : `retirer_valeur_liste()`
   compte les utilisations **avant** d'appeler `retirer()` et redirige avec
   un message d'erreur si le compteur est > 0 (la garde du repository reste
   un filet de sécurité).

L'interface (`listes.html`) reflète la règle en amont : le bouton
« Retirer » est rendu `disabled` quand la valeur est utilisée.

## Décisions techniques

### 1. Exception `ValeurUtiliseeError`

Nouvelle exception dans `src/kpi/bdd/modeles.py` :

```python
class ValeurUtiliseeError(Exception):
    """Levée quand on tente de retirer une valeur encore utilisée."""

    def __init__(self, _table: str, _valeur: str, _utilisations: int) -> None:
        self.table = _table
        self.valeur = _valeur
        self.utilisations = _utilisations
        super().__init__(
            f"« {_valeur} » ({_table}) est utilisée par {_utilisations} événement(s)."
        )
```

`retirer()` :

```python
def retirer(self, _table: str, _valeur: str) -> bool:
    if _table not in TABLES_REFERENTIELLES:
        raise ValueError(f"Table de référence inconnue : {_table}")
    _utilisations = self.compter_utilisation(_table, _valeur)
    if _utilisations:
        raise ValeurUtiliseeError(_table, _valeur, _utilisations)
    _curseur = self._base.connexion.execute(
        f"UPDATE {_table} SET actif = 0 WHERE nom = ? AND actif = 1",
        (_valeur,),
    )
    return bool(_curseur.rowcount)
```

### 2. Route `retirer_valeur_liste()`

Avant l'appel à `retirer()`, compter les utilisations ; si > 0, rediriger
avec un message d'erreur (paramètre `erreur=1` pour choisir le bandeau) :

```python
_utilisations = _referentiels.compter_utilisation(_table, _valeur.strip())
if _utilisations:
    return self._rediriger_vers_listes(
        f"Impossible de retirer « {_valeur.strip()} » : "
        f"{ _utilisations} événement(s) l'utilisent encore.",
        erreur=True,
    )
_retire = _referentiels.retirer(_table, _valeur.strip())
```

`_rediriger_vers_listes(message, erreur=False)` ajoute `&erreur=1` à l'URL
quand `erreur=True` ; `page_listes` lit ce paramètre et passe
`message_erreur` au template à la place de `message`.

### 3. Template `listes.html`

- Bandeau d'erreur :
  ```html
  {% if message_erreur %}
  <div class="bandeau bandeau-erreur">{{ message_erreur }}</div>
  {% elif message %}
  <div class="bandeau bandeau-succes">{{ message }}</div>
  {% endif %}
  ```
- Bouton Retirer désactivé quand utilisé :
  ```html
  <button type="submit" class="secondaire discret-bouton"
          {% if _valeur.utilisation %}disabled
          title="Valeur utilisée par {{ _valeur.utilisation }} événement(s) : retrait impossible"{% endif %}>
    Retirer
  </button>
  ```
- Texte d'aide de la page mis à jour : « Retirer une valeur la retire des
  listes proposées à la saisie. **Une valeur utilisée par au moins un
  événement ne peut pas être retirée.** »

### 4. Tests

- `tests/test_bdd.py` : `retirer()` sur valeur utilisée lève
  `ValeurUtiliseeError` ; sur valeur non utilisée retourne True et passe
  `actif = 0` ; `compter_utilisation()` compte sur les deux colonnes de
  `canal` et `action`.
- `tests/test_web.py` (`TestGestionListes`) :
  - `test_retrait_de_valeur_utilisee` → renommé/remplacé : le POST
    `/listes/retirer` sur « mail » (utilisée) redirige avec le message
    « Impossible de retirer » et la valeur reste active dans `/listes` ;
  - `test_rajout_reactive_une_valeur_retiree` : retirer d'abord une valeur
    **non utilisée** (ex. « tiktok » ajoutée au préalable) ;
  - nouveau test : retrait d'une valeur non utilisée fonctionne (message
    « retiré de la liste », valeur absente de `/listes`) ;
  - nouveau test : le HTML de `/listes` contient `disabled` sur le bouton
    Retirer de la valeur utilisée.
