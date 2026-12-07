# Proposal

## Why

Sur la liste des dossiers (page « Événements »), les filtres avancés se
replient dès que l'utilisateurice lance la recherche avec le bouton
« Filtrer » : l'état déplié ne survit que si le paramètre
`filtres_avances=1` est présent dans l'URL, or ce paramètre n'est ajouté
que par le clic sur le bouton « Filtres avancés » lui-même, pas par la
soumission du formulaire. La spécification existante (contacts-dossiers,
scénario « Filtres avancés révélés ») exige pourtant que « l'état déplié
soit conservé après Filtrer ». L'utilisateurice perd le contexte de sa
recherche et doit redéplier la zone à chaque filtrage.

## What Changes

- Le bouton « Filtrer » conserve la zone des filtres avancés dépliée
  quand elle est dépliée au moment de la recherche (et la laisse
  repliée quand elle est repliée).
- Le comportement est rendu robuste côté serveur : la présence d'au
  moins un filtre avancé actif dans l'URL déploie aussi la zone, pour
  que l'état ne dépende pas uniquement de JavaScript.
- Le bouton « Filtres avancés » qui replie la zone la masque et
  **efface toutes les valeurs saisies** dans les filtres avancés :
  la liste n'est plus filtrée par eux, seule la recherche
  « Personne » subsiste.
- Aucun changement de rupture ; le paramètre d'URL `filtres_avances=1`
  reste le témoin de l'état déplié.

## Capabilities

### New Capabilities

*(aucune)*

### Modified Capabilities

- `contacts-dossiers`: le requirement « Filtres de la liste des
  dossiers (R2-R6) » est précisé — l'état déplié des filtres avancés
  est conservé après « Filtrer » et la zone est dépliée dès qu'un
  filtre avancé est actif.

## Impact

- `src/kpi/web/gabarits/evenements.html` : script de la zone
  « Filtres avancés » (champ caché `filtres_avances` ajouté à la
  soumission du formulaire par « Filtrer »).
- `src/kpi/web/routes.py` : dérivation de `filtres_avances` dans
  `page_evenements` (filtre avancé actif ⇒ zone dépliée).
- `tests/test_web.py` : nouveaux tests du comportement.
- `documentation/utilisateur/` : mise à jour du guide de la liste des
  dossiers si le comportement y est décrit.
