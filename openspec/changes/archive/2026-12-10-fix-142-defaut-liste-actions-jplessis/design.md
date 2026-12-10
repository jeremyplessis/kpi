# Design

## Context

Le mécanisme des valeurs obligatoires (117, 133) vit dans
`src/kpi/bdd/obligatoires.py` : catalogue `VALEURS_OBLIGATOIRES`
(table, rôle, nom, détail), identité suivie dans `parametre`
(clé `obligatoire.<table>.<rôle>`), amorçage à l'ouverture
(`amorcer()`), migration des anciens noms (`ANCIENS_NOMS`) et fusion
du tiret (`_fusionner_tiret_action`). Les défauts de formulaire sont
résolus dans `routes.py::_defauts_obligatoires` /
`_normaliser_defauts`. Le garde-fou de retrait
(`ReferentielRepository`, `ValeurObligatoireError`) s'appuie sur les
rôles suivis. La table `action` est aujourd'hui unique : les colonnes
`action_public_id` et `action_photographe_id` de `suivi_activite` la
référencent toutes deux. Voir `proposal.md` pour la motivation.

Contraintes existantes : renommage libre garanti (117), résolution par
identité, pas de modification de schéma sans migration (AGENTS.md),
précédents de fusion (tiret, 133).

## Goals / Non-Goals

**Goals:**

- Deux référentiels `action_contact` (« Demande » obligatoire) et
  `action_photographe` (« Réponse » obligatoire), garanties actives et
  non supprimables, chacun référencé par sa colonne de
  `suivi_activite`.
- Migration idempotente à l'ouverture : renommage de l'ancienne valeur
  obligatoire vers « Demande », fusion du doublon « Demande », fusion
  du tiret, éclatement de `action` en deux référentiels avec
  re-pointage des événements.
- Défauts uniformes : « Action du contact » → « Demande »,
  « Action de la photographe » → « Réponse », sans exception à la
  règle du défaut unique (133).

**Non-Goals:**

- Ne pas modifier la résolution des actions du moteur KPI par nom
  (`ACTIONS_DEMANDE`, `ACTIONS_SANS_REPONSE`) : « Demande » et
  « Réponse » y ont déjà le comportement voulu.
- Ne pas toucher aux autres référentiels (canal, provenance,
  prestation, statut).
- Ne pas fusionner les tables Google Analytics ni `dossier` (sans
  action).

## Decisions

### D1 — Deux tables dédiées plutôt qu'une table catégorisée

`action` est remplacée par `action_contact` et `action_photographe`
(colonnes `id`, `nom`, `actif`, même gabarit que `canal`).
`suivi_activite.action_public_id` référence `action_contact` ;
`suivi_activite.action_photographe_id` référence
`action_photographe`. Alternative écartée : une table `action` avec
une colonne catégorie — elle obligerait à filtrer chaque liste par la
catégorie, compliquerait `TABLES_REFERENTIELLES` /
`COLONNES_UTILISATION` et n'empêcherait pas une valeur d'apparaître
dans la mauvaise colonne. Deux tables portent l'intégrité
référentielle par la base elle-même, cohérent avec le repository
pattern existant (une table de référentiel = une liste).

### D2 — Rôles obligatoires : `action_demande` et `action_reponse`

Catalogue : `("action_contact", "action_demande", "Demande", None)`
et `("action_photographe", "action_reponse", "Réponse", None)`. La clé
suivie `obligatoire.action.action_non_definie` est migrée vers
`obligatoire.action_contact.action_demande` (identité conservée) ;
`obligatoire.action_photographe.action_reponse` est créée par
l'amorçage standard. `ANCIENS_NOMS` garde pour l'action les anciens
noms « non définie » et « action non définie » (structure étendue en
`dict[tuple[str, str], tuple[str, ...]]`), renommés vers « Demande ».
Le renommage libre reste respecté : une valeur obligatoire renommée
autrement par l'utilisatrice n'est pas forcée.

### D3 — Ordre de la migration : renommer, fusionner, éclater

À l'ouverture, dans cet ordre :

1. **Renommage** de la valeur obligatoire si elle porte un ancien nom
   (mécanisme `ANCIENS_NOMS` inchangé) et **fusion du doublon**
   « Demande » ordinaire dans la valeur obligatoire (nouvelle passe
   `_fusionner_doublon_demande`, même patron que
   `_fusionner_tiret_action` : événements re-pointés, ligne doublon
   supprimée ; sans effet si la valeur obligatoire a été renommée
   librement).
2. **Fusion du tiret** (« - » / « — ») dans la valeur obligatoire
   (`_fusionner_tiret_action` inchangé sur le principe) : les deux
   colonnes convergent vers la valeur obligatoire avant l'éclatement.
3. **Éclatement** (nouvelle passe `_eclater_action`) : pour chaque
   ligne de `action`, copie dans `action_contact` si utilisée en
   colonne `action_public_id`, dans `action_photographe` si utilisée
   en colonne `action_photographe`, **dans les deux si inutilisée** ;
   re-pointage de chaque colonne d'événement vers la copie de sa
   liste ; la table `action` est supprimée en fin de passe.
4. **Cas particuliers appliqués pendant l'éclatement** :
   - la valeur obligatoire renommée « Demande » n'est copiée que dans
     `action_contact` (identité migrée, rôle `action_demande`) ; ses
     références en colonne photographe sont re-pointées vers
     « Réponse » de `action_photographe` (valeur obligatoire créée par
     l'amorçage) ;
   - un « Réponse » ordinaire utilisé en colonne photographe est
     fusionné dans la valeur obligatoire « Réponse » (pas de doublon
     dans la liste photographe) ; utilisé en colonne contact, il
     devient une valeur ordinaire de `action_contact`.

Idempotence : sans table `action`, la passe 3 ne s'exécute pas et la
base conforme n'est pas écrite.

### D4 — Défauts sans exception d'action

`_defauts_obligatoires` résout « Action du contact » par
`nom_obligatoire("action_contact", "action_demande")` et « Action de
la photographe » par `nom_obligatoire("action_photographe",
"action_reponse")` — par identité, comme les autres défauts ; le test
nominal `est_active("action", "Demande")` disparaît. Chaque liste
portant exactement une valeur obligatoire, la règle 133
(option « — » absente, repli du vide sur la valeur obligatoire)
s'applique aux deux, et le Statut reste la seule exception documentée.

### D5 — « Réponse » photographe neutre pour les KPI

Le moteur KPI résout les actions par nom : « Demande » (et
« Réservation ») en colonne contact = demande ; toute autre valeur de
contact hors tiret/relance = réponse ; « RDV » et « Confirmation » en
colonne photographe alimentent leurs indicateurs. « Réponse » en
colonne photographe n'entre dans aucun de ces ensembles : elle est
neutre, aucun changement de `indicateurs.py`. Un « Réponse » créé
dans la liste contact (usage historique éventuel) compte comme une
réponse du contact, déjà couvert par la règle existante.

### D6 — Écran « Listes » : deux sections

La page `/listes` remplace la section « Actions » par deux sections
« Actions du contact » et « Actions de la photographe », chacune avec
son ajout, son renommage et son retrait (`table=action_contact` /
`table=action_photographe`), badge « obligatoire » et bouton
« Retirer » désactivé pour « Demande » / « Réponse ».
`COLONNES_UTILISATION` mappe `action_contact` →
`suivi_activite.action_public_id` et `action_photographe` →
`suivi_activite.action_photographe_id` (une colonne chacune) :
le compteur d'utilisation et la protection D75 s'appliquent par
liste.

### D7 — Import initial par colonne

`outils/import_initial.py` crée chaque valeur du classeur dans le
référentiel de sa colonne (action du contact → `action_contact`,
action de la photographe → `action_photographe`). Une même valeur
présente dans les deux colonnes existe donc dans les deux listes —
même règle que l'éclatement des valeurs inutilisées.

## Risks / Trade-offs

- [Les événements historiques en colonne contact portant l'ancienne
  valeur obligatoire (dont les ex-tirets fusionnés en 133) comptent
  comme des demandes ; ceux en colonne photographe deviennent
  « Réponse »] → conséquence assumée et validée par l'utilisatrice,
  documentée dans les specs (requirement « Valeurs obligatoires
  d'action dans les indicateurs »).
- [Perte de la table `action` : retour arrière impossible sans
  sauvegarde] → la sauvegarde automatique de la base (spec
  `sauvegarde-bdd`) précède toute ouverture migrée ; la passe
  d'éclatement est transactionnelle.
- [Valeur utilisée dans les deux colonnes : deux lignes distinctes
  après éclatement, retirables séparément] → comportement voulu : les
  listes sont indépendantes ; le retrait reste protégé par liste.
- [Renommage libre de « Demande » ou « Réponse » suivi par identité
  pour les défauts, mais le moteur KPI résole par nom] → tension
  préexistante (117), hors périmètre : documentée, non aggravée par
  ce change.
- [La spec 133 mentionnait « action non définie vaut absence d'action
  dans les KPI » mais le moteur ne l'implémentait pas] → le delta
  supprime ce scénario obsolète ; le nouveau comportement est
  cohérent entre spec et code.

## Migration Plan

Tout se passe à l'ouverture de la base, transactionnellement, en plus
du schéma (tables `action_contact` / `action_photographe` créées, FK
et index de `suivi_activite` recâblés — schéma appliqué par
`connexion.py` puis données migrées par `obligatoires.amorcer()`) :

1. Amorçage standard : « Demande » dans `action_contact`, « Réponse »
   dans `action_photographe` (migration de la clé suivie, D2).
2. Renommage de l'ancienne valeur obligatoire si ancien nom, fusion
   du doublon « Demande », fusion du tiret (D3.1-2).
3. Éclatement de `action` avec re-pointage, cas particuliers
   (« Demande »/« Réponse »), suppression de `action` (D3.3-4).
4. Commit unique si écritures ; passes idempotentes.

Retour arrière : restaurer la sauvegarde automatique de la base
(spec `sauvegarde-bdd`).
