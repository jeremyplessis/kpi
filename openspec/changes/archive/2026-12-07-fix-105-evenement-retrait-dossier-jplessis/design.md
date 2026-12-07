# Design

## Context

Aujourd'hui, le champ « Dossier » du formulaire d'événement
(`src/kpi/web/gabarits/saisie.html`) est une liste déroulante alimentée par
`DossierRepository.lister_par_personne()` (ajout : `page_saisie` ligne ~1176,
modification : `page_modifier` ligne ~1354 de `src/kpi/web/routes.py`). Le champ
posté `dossier` alimente `EvenementSuivi.dossier_id` via
`_construire_evenement()` ; à l'ajout, la valeur vide laisse
`SuiviRepository.ajouter()` appliquer les règles automatiques
(`_resoudre_dossier`), et à la modification `mettre_a_jour()` écrit le
`dossier_id` fourni. Aucune modification de schéma n'est nécessaire : la
demande porte uniquement sur l'écran et le flux formulaire.

## Goals / Non-Goals

**Goals :**

- Faire disparaître toute notion de dossier du formulaire d'événement
  (ajout, modification, ré-affichage après erreur).
- Conserver le rattachement contextuel à l'ajout depuis l'écran d'un dossier
  (`?dossier=N`) sans exposer le choix.
- Rendre le `dossier_id` immuable à la modification (valeur stockée
  conservée, y compris NULL).

**Non-Goals :**

- Ne pas toucher aux règles automatiques de rattachement
  (`_resoudre_dossier`, fermeture de dossier) ni au schéma.
- Ne pas toucher aux écrans « + Dossier », détail/modification de dossier,
  ni au rattachement manuel par l'outil `outils/rattacher_dossiers.py`.
- Ne pas gérer le déplacement d'un événement d'un dossier à l'autre (pas
  de besoin exprimé : la suppression/création reste le parcours).

## Decisions

### D1 — Contexte de dossier transporté par un champ caché

À l'ajout depuis l'écran d'un dossier, le gabarit émet
`<input type="hidden" name="dossier" value="N">` uniquement quand
`valeurs.dossier` est renseigné. Le POST continue donc de porter le contexte,
et `CHAMPS_FORMULAIRE` (qui inclut déjà `dossier`) et
`_construire_evenement()` restent inchangés côté ajout.

*Alternative écartée* : dériver le contexte de l'URL d'action du formulaire —
le POST ne porte pas l'URL d'origine de façon fiable et un champ caché est le
mécanisme HTML standard pour ce cas.

### D2 — Immuabilité du dossier à la modification dans la route

`modifier_evenement()` relit l'événement existant (déjà chargé pour le 404)
et écrase `_valeurs["dossier"]` avec le `dossier_id` stocké
(`str(...)` ou `""`) avant `_construire_evenement()`. Le formulaire ne poste
plus de champ dossier visible, mais cette passe neutralise aussi toute valeur
forgée ; `SuiviRepository.mettre_a_jour()` et ses règles de fermeture ne
changent pas.

*Alternative écartée* : retirer l'écriture de `dossier_id` de
`mettre_a_jour()` (repository) — le repository est utilisé par l'import et
l'outil de rattachement, où le `dossier_id` fourni doit pouvoir s'écrire ;
modifier son contrat pour un besoin d'écran aurait un rayon d'effet plus
large.

### D3 — Fin de l'alimentation des listes de dossiers

`page_saisie` et `page_modifier` n'embarquent plus `dossiers` dans le contexte
du gabarit ; l'appel à `DossierRepository.lister_par_personne()` disparaît de
ces deux routes. Le champ visible et son texte d'aide (« Sur
« Automatique »… ») sont retirés du gabarit, ainsi que l'option orpheline
« Dossier #N » du ré-affichage après erreur. `page_saisie` garde la lecture de
`?dossier=N` (présélection de la personne et pré-remplissage du dernier
événement).

### D4 — Persistance du contexte après erreur

Le ré-affichage après erreur (`_reafficher_formulaire`) renvoie les valeurs
postées telles quelles : le champ caché garde le contexte de dossier sans
intervention supplémentaire. À la modification, la même passe D2
s'applique au ré-affichage (le dossier stocké reste neutre, aucun champ
caché n'est nécessaire).

## Risks / Trade-offs

- [Un utilisateur technique peut éditer le champ caché via les outils du
  navigateur] → Application locale sans authentification (usage personnel),
  la surface de risque est identique à celle du champ visible actuel ; la
  modification est de toute façon neutralisée par D2.
- [Un événement historique avec `dossier_id` NULL ne sera jamais rattaché
  automatiquement par une modification] → comportement voulu : la modification
  ne touche pas au rattachement ; l'outil `outils/rattacher_dossiers.py`
  reste le parcours de rattrapage.
- [Ré-affichage après erreur : plus de libellé « Dossier #N » pour un dossier
  inexistant] → cas disparu avec le champ ; le contexte caché est validé par
  `_dossier_ou_404` à l'ouverture de la page.

## Migration Plan

Aucune migration : ni schéma ni données ne changent. Le rollback est un
simple retour arrière du code (branche dédiée).
