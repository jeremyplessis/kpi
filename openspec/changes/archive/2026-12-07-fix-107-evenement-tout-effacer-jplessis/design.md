# Design

## Context

Voir `proposal.md` — Why : « Tout effacer » est aujourd'hui un lien de
navigation (`<a href="...">`) dans `saisie.html`, partagé avec le retour
contextuel de « Fermer » (demande 106). La stack client de l'application
est HTMX + un peu de JavaScript inline ; aucun framework JS lourd. Le
formulaire d'événement sert à la fois à l'ajout (`/evenements`,
éventuellement `?dossier=N` avec préremplissages contextuels et champ
caché `dossier`) et à la modification (`/evenements/<id>/modifier`).

## Goals / Non-Goals

**Goals:**

- « Tout effacer » vide exactement six champs (`action_public`, `canal`,
  `provenance`, `action_photographe`, `canal2`, `commentaire`) côté client,
  sans rechargement ni navigation, sur les deux variantes du formulaire.
- Conserver le comportement de « Fermer » tel quel (106).

**Non-Goals:**

- Ne pas toucher au « Tout effacer » de l'écran dossier
  (`nouveau_dossier.html`), hors périmètre de cette demande.
- Ne pas modifier les routes, le schéma, ni les préremplissages serveur.

## Decisions

### 1. Remplacer le lien par un bouton `type="button"` + JavaScript minimal

Dans `saisie.html`, le `<a>` « Tout effacer » devient un
`<button type="button" class="discret" id="tout-effacer">`. Un petit
script inline (en bas de gabarit, ou dans le bloc existant) écoute le clic
et remet à vide les six champs visés :

- les `<select>` sont repositionnés sur leur option vide (`value=""`) ;
- le `<textarea>` `commentaire` est vidé.

Ratios : un `type="reset"` HTML ne convient pas — il restaurerait les
valeurs par défaut au chargement (valeurs de l'événement en modification,
préremplissages en ajout), alors que l'exigence est de vider les champs.
Une route serveur ne convient pas non plus : elle rechargerait la page et
perdrait les préremplissages non vidés (date, personne, téléphone…).
Alternative écartée : vider tous les champs — contredirait la décision
utilisateurice de ne vider que les six champs de la demande/réponse.

Le bouton reste dans la barre d'actions, à côté du bouton d'enregistrement,
et garde la classe `discret` (style inchangé).

### 2. Ciblage des champs par `id` explicites

Le script sélectionne les champs par leurs `id` (`action_public`, `canal`,
`provenance`, `action_photographe`, `canal2`, `commentaire`), déjà présents
sur les contrôles du gabarit. Pas de parcours générique « tous les champs
du formulaire » : le champ caché `dossier` et les champs « Qui et quand »
doivent rester intacts, et un ciblage explicite documente l'exigence.

### 3. Tests automatisés au niveau gabarit

Les tests `unittest` existants (`tests/test_web.py`) valident le HTML servi.
Le test vérifie la présence du bouton « Tout effacer » (`type="button"`,
pas de `href`), la présence du script, et l'absence de lien `<a>` « Tout
effacer ». Le comportement JS lui-même (vide effectif des champs) est
couvert par le test manuel : pas de driver navigateur dans le projet.

## Risks / Trade-offs

- [Le JS inline ne s'exécute pas (JS désactivé)] → le bouton ne fait alors
  rien, sans casser le formulaire ; dégradation acceptable pour un outil
  local. Le lien « Fermer » reste la sortie.
- [Dérive du gabarit : un nouveau champ ajouté au formulaire ne serait pas
  vidé] → le ciblage explicite par `id` rend l'oubli visible à la relecture
  du script ; le test liste les six `id` visés.
- [Suppression du lien partagé avec 106] → l'exigence « Retour contextuel
  de l'abandon » est amendée dans le delta spec pour ne plus citer
  « Tout effacer » ; l'archive mettra la spec principale à jour.

## Migration Plan

Modification purement gabarit/script, aucune donnée ni route impactée.
Déploiement = redémarrage du serveur local ; retour arrière = revert du
seul commit.
