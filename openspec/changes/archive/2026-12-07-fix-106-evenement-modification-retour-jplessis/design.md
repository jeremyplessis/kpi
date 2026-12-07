# Design

## Context

Voir `proposal.md` — Why : l'abandon du formulaire de modification d'un
événement perd le contexte de navigation.

État actuel du code :

- Le lien « Fermer » de l'en-tête et le lien « Tout effacer » des
  actions du gabarit `saisie.html` partagent la même expression Jinja2 :
  `href` vaut `/dossier/{{ dossier_actif.id }}` si `dossier_actif` est
  défini, sinon `/`.
- `page_saisie` (ajout) définit `dossier_actif` quand le formulaire est
  ouvert avec `?dossier=N` : l'abandon de l'ajout est déjà contextuel.
- `page_modifier` (modification, route `/evenements/<id>/modifier`) ne
  définit **pas** `dossier_actif` : le gabarit retombe sur `/`,
  c'est-à-dire la liste des dossiers.
- `_reafficher_formulaire` (ré-affichage après erreur, utilisé par
  `modifier_evenement`) ne le définit pas non plus.
- L'événement porte son rattachement (`dossier_id`, conservé tel quel à
  la modification, demande 105) : le dossier de retour est connu sans
  aucun paramètre d'URL supplémentaire.

## Goals / Non-Goals

**Goals**

- « Fermer » et « Tout effacer » du formulaire de modification pointent
  vers l'écran du dossier de l'événement (`/dossier/<id>`).
- Ce retour survit au ré-affichage après erreur de validation.
- Repli sûr sur `/` quand l'événement n'a pas de dossier (`dossier_id`
  absent).

**Non-Goals**

- Pas de nouveau paramètre d'URL `retour` : contrairement au formulaire
  de dossier (demande 98), il n'existe qu'un seul point d'entrée vers la
  modification d'un événement (la liste « Événements du dossier »), le
  contexte est donc déterministe — le dossier stocké de l'événement.
- Pas de changement au formulaire d'ajout, ni aux redirections de succès
  (`_rediriger_evenement`, déjà contextuelles).
- Pas de changement du champ caché `dossier` ni des règles de
  rattachement (105).

## Decisions

### 1. Réutiliser `dossier_actif` plutôt qu'introduire une variable dédiée

`page_modifier` et `_reafficher_formulaire` (quand `_identifiant` est
fourni) chargent l'événement ; il suffit de charger le dossier via
`DossierRepository.obtenir(dossier_id)` et de le poser dans le contexte
sous la clé existante `dossier_actif`.

- **Pour** : une seule expression à modifier dans le gabarit… en fait
  aucune : le gabarit reste inchangé, il devient simplement correct en
  modification ; cohérence avec l'ajout (`?dossier=N`).
- **Alternatives écartées** :
  - variable dédiée `url_abandon` (comme `modifier_dossier.html`) :
    aurait demandé de dupliquer la logique de repli dans deux contextes
    et de retoucher le gabarit pour un bénéfice nul ;
  - paramètre `retour` propagé par l'URL et un champ caché : surdimensionné,
    un seul point d'entrée (voir Non-Goals) — et le dossier stocké est
    plus fiable qu'un paramètre façonnable à la main.

### 2. Repli sur `/` quand le dossier est absent

Un événement peut ne pas être rattaché (`dossier_id` null). L'obtention
du dossier peut aussi échouer (dossier supprimé en cascade — la
suppression d'un dossier supprime ses événements, donc ce cas est
théorique, mais `obtenir` retourne `None` sans lever). Ne pas définir
`dossier_actif` dans ces cas laisse le gabarit retomber sur `/` :
comportement actuel conservé, aucune 404 au clic sur « Fermer ».

### 3. `Tout effacer` suit le même lien

Les deux liens partagent déjà la même expression. Sur l'écran de
modification, « Tout effacer » pointera donc vers l'écran du dossier —
cohérent : c'est aussi un abandon, et le formulaire est réaffiché
pré-rempli depuis l'événement à la réouverture.

## Risks / Trade-offs

- [`dossier_actif` a aussi un usage de pré-remplissage à l'ajout] → En
  modification, le gabarit ne l'utilise que pour l'URL d'abandon et le
  champ caché `dossier` n'est rendu que si `identifiant` n'est **pas**
  défini ; poser l'objet dossier ne modifie donc aucun champ du
  formulaire de modification. À vérifier par test de non-régression
  (le POST conserve le `dossier_id` stocké, 105).
- [Une personne arrive sur `/evenements/<id>/modifier` par une URL
  forgée, sans venir de l'écran du dossier] → Le retour reste le
  dossier de l'événement : c'est la seule liste d'événements où
  celui-ci apparaît, le comportement reste pertinent.

## Migration Plan

Modification web pure, sans schéma ni dépendance : déploiement =
redémarrage du serveur local. Rollback = retour à l'état précédent du
dépôt.

## Open Questions

Aucune.
