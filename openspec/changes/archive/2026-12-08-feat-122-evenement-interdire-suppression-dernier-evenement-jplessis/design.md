# Design

## Context

La suppression d'un événement passe par une page de confirmation
(`GET /evenements/<id>/supprimer`, gabarit
`confirmation_suppression.html`) puis un POST
(`/evenements/<id>/supprimer`) qui appelle
`SuiviRepository.supprimer` et redirige via `_rediriger_evenement`
(retour à l'écran du dossier, bandeau « enregistré », demande 108).
Voir `proposal.md` pour la motivation de l'interdiction.

Aujourd'hui, `SuiviRepository` sait compter les événements d'un
dossier indirectement (`lister_par_dossier`), mais n'offre pas de
comptage léger ni de garde de suppression. Les événements sans dossier
(`dossier_id` NULL, héritages de l'import) existent toujours : ils ne
sont concernés par aucune règle de dossier.

## Goals / Non-Goals

**Goals:**

- Garantir l'invariant « un dossier contient toujours au moins un
  événement » au niveau du dépôt (défense en profondeur) et de l'UI
  (la confirmation n'offre pas la suppression).
- Message d'erreur explicite et contextuel si le POST est forgé.

**Non-Goals:**

- Ne pas toucher à la suppression en cascade d'un dossier (93) :
  supprimer le dossier supprime ses événements, y compris le dernier.
- Ne pas masquer le bouton « Supprimer » de la liste des événements
  du dossier : la page de confirmation reste le point d'explication
  unique (et gère le cas des événements consultés depuis ailleurs).
- Ne pas empêcher la suppression d'un événement sans dossier.
- Pas de migration de schéma : l'invariant est applicatif, les données
  existantes ne sont pas touchées.

## Decisions

### 1. Garde dans `SuiviRepository.supprimer` (source de vérité)

`SuiviRepository` gagne un comptage
`compter_par_dossier(_dossier_id) -> int` (`SELECT COUNT(*)`), et
`supprimer` refuse par `ValueError` la suppression quand
l'événement appartient à un dossier qui ne contient que lui. Le
refus est levé dans le dépôt, pas seulement dans la route : toute
future écriture (script, import) hérite de l'invariant.

**Alternative écartée** : une contrainte `CHECK`/trigger SQL. Le
schéma ne se modifie pas sans migration (règle projet), et un trigger
de suppression est plus opaque à tester qu'un dépôt unittesté.

### 2. Page de confirmation informative, pas de bouton

`page_supprimer` transmet au gabarit un booléen
`dernier_du_dossier` (l'événement a un dossier et
`compter_par_dossier == 1`). Le gabarit affiche alors, à la place du
formulaire, un paragraphe expliquant qu'un dossier doit toujours
conserver au moins un événement (avec la mention « Supprimer le
dossier entier » comme issue possible) et ne propose que le lien de
retour contextuel existant (108).

**Alternative écartée** : afficher le bouton désactivé. Un bouton
visible mais mort est moins clair qu'une explication ; le projet
privilégie déjà la page de confirmation comme lieu d'explication.

### 3. POST refusé avec bandeau d'erreur sur l'écran du dossier

`supprimer_evenement` attrape le `ValueError` du dépôt et redirige
vers `/dossier/<id>?erreur=<message>` au lieu de le traduire en 404
(aujourd'hui, `ValueError` sert aussi à « événement inconnu »). La
route distingue donc les deux cas avant d'appeler le dépôt : 404 si
l'événement n'existe pas, redirection d'erreur si c'est le dernier du
dossier. `dossier_detail.html` gagne le bandeau
`bandeau bandeau-erreur` pour le paramètre `erreur`, sur le modèle de
`listes.html` — le squelette CSS existe déjà dans `base.html`.

**Alternative écartée** : réutiliser le bandeau info
(`message_info`). Un refus est une erreur ; le projet distingue déjà
partout bandeau info et bandeau erreur.

### 4. Événement sans dossier : hors du périmètre

Un événement `dossier_id` NULL reste supprimable librement :
l'invariant protège les dossiers, pas les événements isolés.

## Risks / Trade-offs

- [Deux événements créés pour un dossier, l'un supprimé, l'autre
  renvoyé à la confirmation normale] → Comportement voulu : dès que
  le dossier a 2 événements, la suppression redevient possible.
- [Comptage puis suppression non atomiques] → Application locale
  mono-utilisatrice sur SQLite, une seule connexion par requête : pas
  de concurrence réaliste ; la garde est dans la même transaction que
  la suppression.
- [`ValueError` surchargée dans `supprimer`] → La route effectue le
  404 sur l'inexistence **avant** d'appeler `supprimer`, le `ValueError`
  du dépôt ne peut donc plus être confondu avec « inconnu » dans le
  flux web ; le dépôt garde une seule exception simple, testée.

## Migration Plan

Aucune migration : déploiement par simple mise à jour du code. Les
bases existantes ne contiennent pas de dossier vide aujourd'hui
(l'invariant préserve un état qui n'a jamais été légal), aucun
nettoyage requis. Retour arrière = revert du commit.

## Open Questions

*(aucune)*
