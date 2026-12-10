# Design

## Context

Les quatre formulaires (création / modification de dossier, création /
modification d'événement, ré-affichages après erreur inclus) partagent la
macro Jinja `champ_select` qui rend une option vide « — » sélectionnée
quand aucune valeur n'est fournie. Les valeurs par défaut sont
calculées côté serveur dans `routes.py` (`_valeurs_nouveau_dossier`,
`_valeurs_formulaire_vierges`, `_valeurs_depuis_evenement`,
`_valeurs_modification`). Les valeurs obligatoires sont déjà définies
et suivies par identité dans `src/kpi/bdd/obligatoires.py`
(`VALEURS_OBLIGATOIRES`, table `parametre`). Le moteur KPI
(`src/kpi/kpi/indicateurs.py`) étiquette aujourd'hui l'absence de canal
par le littéral `"(vide)"`. Voir `proposal.md` pour la motivation.

Décisions arbitrées avec l'utilisateurice :

1. la valeur obligatoire affichée par défaut est **stockée
   explicitement** à l'enregistrement (plus de NULL pour ces champs) ;
2. l'option « — » **disparaît** des listes concernées (elle reste sur
   le Statut, qui a deux valeurs obligatoires) ;
3. dans les KPI, « (vide) » est remplacé par le nom courant de la
   valeur obligatoire, NULL et « non défini » étant regroupés.

## Goals / Non-Goals

**Goals :**

- Valeur obligatoire unique sélectionnée par défaut sur les quatre
  formulaires, résolue par identité (renommage supporté).
- Exception « Action du contact » → « Demande » sur les quatre
  formulaires.
- Statut inchangé (« — » conservé).
- Normalisation KPI de l'absence de canal sous la valeur obligatoire.

**Non-Goals :**

- Aucune migration des données existantes : les événements et dossiers
  déjà stockés avec NULL restent NULL (ils s'affichent « non défini »
  par la normalisation KPI, mais les colonnes ne sont pas réécrites).
- Aucun changement des règles métier de calcul (demandes, réponses,
  ghosting) : la valeur obligatoire reste une valeur ordinaire du
  référentiel.
- Pas de suivi par identité de la valeur « Demande » (voir décision 2).

## Decisions

### 1. Défauts calculés côté serveur, résolus par identité

Une méthode d'aide du serveur web (ex. `_defauts_obligatoires(_base)`)
retourne, pour chaque champ concerné, le **nom courant** de la valeur
obligatoire de son référentiel, résolu via
`obligatoires.roles_obligatoires` (identités suivies dans `parametre`).
Elle alimente `_valeurs_nouveau_dossier` et
`_valeurs_formulaire_vierges` ; `_valeurs_depuis_evenement` et
`_valeurs_modification` n'appliquent le défaut que champ par champ
quand la valeur stockée est vide. Les gabarits restent passifs : ils
rendent la valeur fournie, aucune liste n'est modifiée en JavaScript au
chargement.

*Alternative rejetée* : nom « non défini » en dur dans les gabarits —
casserait au premier renommage de la valeur obligatoire.

### 2. Exception « Demande » résolue par nom actif

« Demande » n'est pas une valeur obligatoire suivie : sa résolution se
fait par recherche du nom actif « Demande » dans le référentiel
`action`. Si elle est absente ou inactive, le champ « Action du
contact » n'a pas de défaut (aucune valeur présélectionnée) ; le
comportement actuel de `creer_dossier` (`action_public or "Demande"`)
est remplacé par la valeur affichée, soumise par le formulaire.

*Alternative rejetée* : ajouter un rôle obligatoire « Demande » à
`VALEURS_OBLIGATOIRES` — hors périmètre : « Demande » est une valeur
métier déplaçable, pas un garde-fou du fonctionnement.

### 3. Macro `champ_select` paramétrée sur l'option vide

La macro accepte un paramètre booléen (ex. `_option_vide`, défaut
vrai). Les appels des listes concernées passent faux : l'option « — »
n'est plus rendue. Le Statut (deux valeurs obligatoires) et les autres
listes non concernées la conservent. Même paramètre sur les trois
gabarits (`nouveau_dossier.html`, `modifier_dossier.html`,
`saisie.html`) pour éviter la divergence des macros.

### 4. « Tout effacer » réinitialise aux défauts

Le script du gabarit `saisie.html` ne vide plus les listes : il
restaure la valeur par défaut portée par un attribut `data-defaut`
posé sur chaque `select` par le serveur (nom courant de la valeur
obligatoire, « Demande » pour l'action du contact). Le commentaire est
vidé ; date et champ caché dossier restent inchangés.

### 5. Normalisation KPI de l'absence de canal

Le moteur KPI remplace le littéral `"(vide)"` par le nom courant de la
valeur obligatoire du référentiel `canal`, résolu par identité (le nom
est passé aux indicateurs avec les données, ou résolu à l'ouverture de
base et injecté). Les groupements par canal et canal de réponse
regroupent NULL et « non défini » sous cette étiquette. Les autres
groupements (« (vide) » du statut, déjà converti en « prospect » par
règle métier) sont inchangés.

### 6. Ré-affichage et POST défensifs

Le ré-affichage après erreur reprend les valeurs postées ; comme « — »
n'existe plus, un POST forgé avec champ vide est normalisé au défaut
obligatoire avant enregistrement (défense en profondeur, les listes
fermées restant vérifiées par ailleurs).

## Risks / Trade-offs

- [Les données historiques NULL cohabitent avec « non défini » stocké]
  → Mitigation : aucun calcul ne distingue les deux (normalisation
  KPI, affichage des événements identique) ; pas de migration prévue.
- [Renommage de la valeur obligatoire « non défini » après
  enregistrement de défauts] → Mitigation : résolution par identité
  (`parametre`) partout, le nom stocké en clair dans les libellés
  suivra le référentiel au rendu.
- [« Demande » absente ou inactive du référentiel `action`] →
  Mitigation : pas de défaut pour « Action du contact », la saisie
  reste valide (le champ peut rester vide, comportement actuel).
- [Les listes fermées perdent l'expression explicite « pas de valeur »]
  → Trade-off accepté : « non défini(e) » désigne déjà l'absence dans
  les référentiels ; le Statut seul garde « — ».

## Migration Plan

Aucune migration de schéma ni de données. Déploiement = mise à jour du
code. Retour arrière : les valeurs « non défini(e) » stockées restent
des valeurs de référentiel valides ; l'ancien code les affiche et les
calcule comme des valeurs ordinaires.

## Open Questions

- Le panneau de filtres ou exports KPI éventuels qui reprendraient
  l'étiquette « (vide) » seront alignés au fil de l'eau (aucune
  occurrence connue hors `indicateurs.py`).
