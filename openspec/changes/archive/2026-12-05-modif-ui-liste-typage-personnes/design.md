# Design: Étiquettes colorées pour le type de personne (client / prospect)

## Vue d'ensemble

Changement purement présentationnel : aucun impact sur les données, le
schéma, les routes ou le moteur de calcul. Le statut dérivé de la
personne (`statut_derive()`, déjà calculé dans `lister_cartes()` et passé
au gabarit du dossier) est simplement rendu dans un badge au lieu d'un
texte brut.

## Décisions techniques

### 1. Classes CSS dans la charte (base.html)

Le style `.badge` existe déjà (pilule arrondie, bordure 1px,
`.badge-ghost` et `.badge-sans-mouvement` en variante). On ajoute deux
variantes de statut, avec couleurs exclusivement issues de la palette :

```css
/* Type de personne : prospect (jaune) / client (vert) */
.badge-prospect {
  border-color: #DAB941;            /* jaune foncé, nuance 03→01 */
  background: #F1E3A1;              /* jaune clair, nuance 01 */
  color: #353F38;                   /* sapin : texte lisible */
}
.badge-client {
  border-color: #ABA857;            /* vert clair foncé, nuance 03 */
  background: #E8E6D0;              /* vert clair très clair, nuance 03 */
  color: #475836;                   /* vert foncé, nuance 04 */
}
```

Le texte « prospect » est en sapin #353F38 (et non en jaune) : la règle de
la charte impose du texte foncé sur fond clair, et #DAB941 sur #F1E3A1
n'offrirait pas un contraste suffisant.

### 2. Sélection de la classe de badge

Le statut est une valeur libre du référentiel `statut_contact`
(« prospect », « client », mais potentiellement d'autres valeurs). Plutôt
qu'un test `if/elif` en Jinja dans chaque gabarit, on introduit un filtre
Jinja2 `classe_statut` dans `routes.py` (à côté des filtres existants
comme `date_fr`) :

```python
def _classe_statut(_statut: str | None) -> str:
    """Classe CSS du badge selon le statut de la personne."""
    if _statut == "client":
        return "badge badge-client"
    if _statut == "prospect":
        return "badge badge-prospect"
    return "badge"
```

Cela centralise la règle, la rend testable et réutilisable par les deux
gabarits. Les valeurs sont comparées en minuscules après `strip()` pour
tolérer les variations de saisie ; tout autre statut (inconnu, vide)
reçoit l'étiquette neutre `.badge`.

### 3. Gabarit evenements.html (carte de dossier)

Le `<span class="carte-statut">` devient :

```jinja
<span class="carte-statut">
  <span class="{{ _carte.statut | classe_statut }}">
    {{ _carte.statut or "statut inconnu" }}
  </span>
</span>
```

Le conteneur `carte-statut` est conservé pour ne pas perturber la mise en
page flex de la carte (le badge hérite de la taille de police réduite).

### 4. Gabarit dossier_detail.html (en-tête du dossier)

Le texte brut « — prospect » est remplacé par une étiquette placée dans
la ligne des badges, à côté de `badge-etat` :

```jinja
<p>
  <span class="badge badge-etat">État : {{ etat }}</span>
  <span class="{{ carte.statut | classe_statut if carte and carte.statut else 'badge' }}">
    {{ carte.statut if carte and carte.statut else "statut inconnu" }}
  </span>
  {# badges ghost / sans mouvement inchangés #}
</p>
```

## Alternatives écartées

- **Test Jinja en dur dans chaque gabarit** : duplique la règle dans deux
  templates, non testable isolément.
- **Couleurs inversées (prospect bleu)** : le jaune signale « à
  transformer », cohérent avec l'usage du jaune « zone de ghosting » dans
  les graphiques ; décision validée par l'utilisatrice.
- **Modifier `lister_cartes()` pour renvoyer la classe** : mélanger
  présentation et accès aux données, contraire au Repository pattern.

## Tests

- `tests/test_web.py` : nouveau scénario dans `TestListeDossiers` — la
  page « / » contient `badge-prospect` (Alice) et `badge-client` (Bob) ;
  nouveau scénario dans `TestEcranDossier` — l'écran du dossier porte le
  badge du bon type à côté de `badge-etat` ; scénario statut inconnu —
  étiquette neutre avec « statut inconnu ».
- Vérification de la charte : `TestCharteGraphique` — les deux nouvelles
  classes n'utilisent que des couleurs de la palette.
- Non-régression : `test_carte_complete_et_cliquable` continue de passer
  (le libellé du statut reste présent dans le HTML).
