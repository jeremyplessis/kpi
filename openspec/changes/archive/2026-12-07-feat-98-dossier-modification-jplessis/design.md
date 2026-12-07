# Design

## Context

Voir `proposal.md` pour la motivation. État actuel pertinent :

- le statut affiché d'une personne est **dérivé** à la lecture
  (`DossierRepository.statut_derive` : cliente si `date_passage_client`
  renseignée, sinon statut du dernier événement) ; les événements
  portent `statut_contact_id` et le moteur KPI regroupe par statut en
  lisant le statut de la première demande de chaque personne ;
- le détail d'un dossier est **dérivé** de son dernier événement portant
  un détail (requête de `lister_cartes`) ; les événements portent
  `prestation_id` + `detail_prestation_id` (deux référentiels
  indépendants) ;
- la table `prestation` porte une contrainte `nom UNIQUE`, incompatible
  avec des couples (nom, détail) comme lignes ;
- les migrations de schéma sont idempotentes et inline
  (`BaseDonnees._migrer_schema` + `_ajouter_colonne_si_absente`), les
  passes de données idempotentes s'exécutent au démarrage (motif
  « reprise des dossiers aboutis ») ;
- le moteur KPI regroupe « par statut » (demandeurs ouverts,
  conversions, taux de conversion) : la dimension statut change de
  source (statut stocké de la personne) et doit être adaptée.

## Goals / Non-Goals

**Goals :**

- Icône ✏️ + formulaire de modification du dossier (hors
  événements), accessible depuis le détail (à côté de la corbeille)
  et chaque carte de la liste.
- Modèle à trois entités : Dossier, Personne (porte le statut),
  Prestation (porte le détail).
- Migration idempotente des bases existantes, sans perte de données.

**Non-Goals :**

- Modifier les événements depuis ce formulaire (écrans existants).
- Permettre la réaffectation d'un dossier à une autre personne (nom
  figé), ou la modification de la date d'ouverture.
- Toucher au moteur KPI ou aux référentiels autres que
  `detail_prestation`.
- Fournir un rollback automatique : la base est un fichier unique, la
  sauvegarde/copie du fichier reste la procédure de retour arrière
  (documentée).

## Decisions

### D1 — Statut stocké : colonne `personne.statut_contact_id`, exit les événements

Colonne nullable référençant `statut_contact(id)` (FK, cohérente avec
la protection D75 et le référentiel éditable). NULL = « statut
inconnu ». Le statut **quitte les événements** : la colonne
`suivi_activite.statut_contact_id` et son index sont supprimés, le
champ « Statut » disparaît du formulaire d'événement (ajout et
modification). *Alternative rejetée* : colonne TEXT libre — perd
l'intégrité référentielle et la cohérence avec la page « Listes ».

- **Évolutions du statut** : (a) passage client automatique — la passe
  existante du cycle de vie pose `date_passage_client` et le statut
  stocké devient « client », définitivement ; (b) modification manuelle
  depuis le formulaire de modification d'un dossier, une cliente ne
  pouvant pas être rétrogradée. Les événements n'écrivent plus aucun
  statut.
- **« + Dossier »** : le champ statut du bloc Personne alimente le
  statut stocké de la personne (plus le premier événement).
- **Lecture** : `statut_derive` est remplacé par une lecture directe de
  la colonne (cartes, en-tête, remontée « + Dossier », filtre statut,
  moteur KPI — voir D8).
- *Alternatives rejetées* : conserver le statut sur les événements en
  plus du statut stocké (deux sources de vérité) ; conserver la
  dérivation à la lecture et n'ajouter qu'un override manuel — toutes
  deux refusées par la demande (« le champ devient caduque, il migre
  vers Personne »).

### D2 — Prestation entité : table reconstruite `(nom, détail)`

La table `prestation` est reconstruite en migration pour lever la
contrainte `nom UNIQUE` :

```text
prestation(id, nom TEXT NOT NULL, detail TEXT, actif)
UNIQUE (nom, COALESCE(detail, ''))
```

- chaque couple (nom, détail) est une ligne ; un nom sans détail reste
  une ligne (`detail` NULL) ;
- `dossier.prestation_id` et `suivi_activite.prestation_id` référencent
  le couple ; la colonne `suivi_activite.detail_prestation_id` est
  supprimée, puis la table `detail_prestation` est supprimée ;
- *Alternative rejetée* : conserver `detail_prestation` et stocker le
  couple côté dossier (colonne `detail_prestation_id` sur `dossier`) —
  c'était l'option « Détail sur le dossier », refusée.

Reconstruction (SQLite ≥ 3.25, requis par Python 3.13) :
`ALTER TABLE prestation RENAME TO prestation_ancienne` (les FK de
`suivi_activite` et `dossier` suivent le renommage), création de la
nouvelle table, copie des lignes à `id` conservés, index unique sur
`(nom, COALESCE(detail, ''))`, suppression de l'ancienne. Idempotent :
la passe ne s'exécute que si la colonne `detail` manque.

### D3 — Résolution des couples

`ReferentielRepository` gagne la résolution
`obtenir_ou_creer_couple(nom, détail)` : retrouve la ligne (nom,
COALESCE(détail,'')) active, sinon la crée. Utilisée par la saisie
d'événement, « + Dossier » et le formulaire de modification. Les
listes déroulantes des formulaires listent les **noms distincts** et
les **détails distincts** de `prestation` (pas les couples).

### D4 — Migration des données existantes (passe de démarrage)

Passe unique et idempotente exécutée au démarrage, après le
rattachement des orphelins (même motif que la reprise du cycle de
vie) :

1. pour chaque personne : la colonne `statut_contact_id` reçoit le
   statut tel que dérivé aujourd'hui (cliente si passage client,
   sinon statut du dernier événement), uniquement si NULL ; puis
   suppression de la colonne `suivi_activite.statut_contact_id` et de
   son index ;
2. pour chaque événement : (prestation.nom, détail) → couple →
   `prestation_id` du couple ; puis suppression de la colonne
   `detail_prestation_id` et de la table `detail_prestation` ;
3. pour chaque dossier : couple formé de sa prestation et du dernier
   détail connu de ses événements (même lecture qu'aujourd'hui) →
   `dossier.prestation_id`.

Un second démarrage ne modifie rien (les colonnes et la table
`detail_prestation` n'existent plus, la colonne de statut est
renseignée). Un événement portant un détail sans prestation est un cas
limite : son détail ne peut pas devenir un couple (pas de nom) — il
est conservé tel quel (le couple n'est créé que pour les événements
avec prestation).

### D5 — Routes et gabarit de modification

- `GET /dossier/{id}/modifier` → gabarit `modifier_dossier.html`
  (blocs Personne / Prestation du « + Dossier », sans bloc événement ;
  nom affiché figé) ;
- `POST /dossier/{id}/modifier` → vérification d'origine,
  validations (téléphone unique hors personne courante, statut non
  rétrogradable pour une cliente, résolution du couple), puis
  redirection contextuelle avec un bandeau « Dossier modifié. » :
  vers `/` quand le formulaire portait `retour=liste` (icône ✏️
  d'une carte), sinon vers `/dossier/{id}` ; erreurs → réaffichage
  avec les valeurs saisies (statut 400) ;
- icône ✏️ sur chaque carte (`evenements.html`, classe
  `modifier-dossier`, à côté de l'icône de suppression) et la même
  icône dans la ligne du nom de l'en-tête du dossier
  (`dossier_detail.html`, à côté de la corbeille).

### D6 — Filtres, remontée et page « Listes »

- filtres statut/téléphone/email : lus sur `personne` (le statut sur
  la colonne stockée) ; filtres prestation (nom) et détail : lus sur
  la prestation **du dossier** ; les autres filtres restent fondés
  sur les événements ;
- la remontée automatique du « + Dossier » lit le statut stocké ;
- la page « Listes » retire `detail_prestation` ; la liste
  « Prestations » affiche les couples (« Nom — Détail ») ;
  `compter_utilisation("prestation", …)` compte aussi
  `dossier.prestation_id` ; le renommage d'un couple ne touche que la
  ligne du couple (le nom des autres couples est inchangé).

### D7 — Outil d'import initial

`outils/import_initial.py` est aligné : résolution des couples pour
les événements importés, plus d'écriture dans `detail_prestation`,
plus de statut sur les événements — le statut stocké de chaque
personne importée reçoit le statut de sa dernière ligne (ou « client »
si `date_passage_client` est renseignée).

### D8 — Moteur KPI : dimension « statut » lue sur la personne

Les indicateurs groupés « par statut » (demandeurs ouverts, nombre de
conversions, taux de conversion) remplacent la règle « statut de la
première demande de la personne » par le **statut stocké de la
personne** (jointure `suivi_activite.personne_id →
personne.statut_contact_id`). Une personne sans statut stocké vaut
« prospect » (défaut historique conservé, y compris pour les
données migrées). Hiérarchies, niveaux, catégorie fictive « Tous »,
graphiques et libellés sont inchangés ; seule la source de la
dimension change.

## Risks / Trade-offs

- [Reconstruction de la table `prestation`] → passe protégée par
  transaction, copie à ids conservés (aucune FK ne change), testée
  sur base migrée et base vierge ; idempotence par détection de la
  colonne `detail`.
- [Détail d'un événement sans prestation, cas limite] → conservé
  tant que possible ; les couples ne sont créés que si un nom existe ;
  documenté et testé pour garantir l'absence de perte côté dossiers.
- [Statut manuel écrasé par un événement ultérieur] → n'existe plus :
  les événements n'écrivent plus de statut ; le statut évolue par le
  cycle de vie (client définitif) et par le formulaire du dossier.
  Documenté dans le guide utilisateur.
- [Perte du statut historique par événement] → seul le statut du
  dernier événement de chaque personne survit à la migration (avant
  suppression de la colonne) ; arbitrages validés avec
  l'utilisatrice, la colonne disparaît volontairement.
- [Sémantique KPI « par statut » change légèrement] → la dimension
  devient le statut actuel de la personne au lieu du statut de sa
  première demande ; documenté dans la doc technique, tests témoins
  recalculés à la main.
- [Doublons de noms dans la page « Listes » (un couple par ligne)]
  → affichage « Nom — Détail » pour lever l'ambiguïté ; les
  formulaires utilisent les listes distinctes.

## Migration Plan

1. Déployer : le démarrage applique le schéma (D1, D2) puis la passe
   de données (D4), dans une transaction par étape.
2. Vérification post-démarrage : tests automatisés de migration sur
   une base de données synthétiques pré-remplie (valeurs témoins
   calculées à la main).
3. Retour arrière : pas de migration descendante ; restaurer la
   copie du fichier `kpi.sqlite3` (procédure existante de sauvegarde).

## Open Questions

(aucune — les arbitrages ont été validés avec l'utilisatrice.)
