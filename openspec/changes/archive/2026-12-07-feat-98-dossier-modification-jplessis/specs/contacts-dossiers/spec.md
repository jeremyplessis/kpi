# Spec Delta

## ADDED Requirements

### Requirement: Bouton de modification d'un dossier

Chaque dossier offre un accès direct à la modification de ses
informations (hors événements) : l'écran de détail d'un dossier porte
une icône de modification ✏️ à côté de l'icône de suppression, et
chaque carte de dossier de la liste des dossiers porte la même icône
de modification, distincte de l'icône de suppression. Comme l'icône
de suppression, l'icône de modification n'altère ni le lien principal
de la carte vers l'écran du dossier, ni le liseré, ni les badges.

#### Scenario: Icône de modification sur l'écran du dossier

- **WHEN** l'écran de détail d'un dossier est affiché
- **THEN** une icône de modification ✏️ est présente à côté de
  l'icône de suppression, dans la ligne du nom de l'en-tête du
  dossier, et ouvre le formulaire de modification de ce dossier

#### Scenario: Icône de modification sur chaque carte

- **WHEN** la liste des dossiers est affichée
- **THEN** chaque carte de dossier porte une icône de modification
  qui est un lien distinct vers le formulaire de modification de ce
  dossier, aux côtés de l'icône de suppression
- **AND** ce lien porte le paramètre `retour=liste` : l'abandon du
  formulaire ramène à la liste des dossiers
- **AND** le lien principal de la carte, son liseré et ses badges
  restent inchangés

### Requirement: Formulaire de modification d'un dossier (hors événements)

Le formulaire de modification d'un dossier (route
`/dossier/<id>/modifier`) permet de corriger les informations du
dossier sans toucher aux événements. Il affiche deux blocs :

- **Personne** : le nom est figé (affiché, non modifiable — le dossier
  ne peut pas être réaffecté à une autre personne) ; le téléphone,
  l'email et le statut sont modifiables ;
- **Prestation** : le nom et le détail sont modifiables.

Les champs sont pré-remplis avec les valeurs actuelles. À
l'enregistrement (POST) : la vérification d'origine s'applique comme à
toute écriture ; le téléphone non vide doit rester unique parmi les
autres personnes ; un nom ou un détail de prestation absent du
référentiel est créé automatiquement (même règle que « + Dossier ») ;
le statut d'une personne devenue cliente ne peut pas être ramené à
« prospect » (passage client définitif). En cas de succès,
l'utilisateurice est redirigée avec un bandeau de confirmation vers
l'écran du dossier, ou vers la liste des dossiers quand le formulaire
a été ouvert depuis l'icône d'une carte (`retour=liste`) ; en cas
d'erreur, le formulaire est réaffiché avec les valeurs saisies et des
messages par champ.

#### Scenario: Accès et pré-remplissage

- **WHEN** l'utilisateurice ouvre le formulaire de modification d'un
  dossier dont la personne a pour téléphone « 06 11 22 33 44 », pour
  email « a@b.fr », pour statut « prospect », et dont la prestation
  est « Mariage » / « Château »
- **THEN** le formulaire affiche ces valeurs, le nom de la personne est
  présent mais non modifiable, et aucun champ d'événement n'apparaît

#### Scenario: Enregistrement valide

- **WHEN** l'utilisateurice valide le formulaire avec un téléphone, un
  email, un statut, un nom et un détail de prestation valides
- **THEN** les coordonnées et le statut de la personne sont mis à
  jour, la prestation du dossier devient le couple (nom, détail) saisi,
  et la redirection mène à l'écran du dossier avec un bandeau
  confirmant l'enregistrement

#### Scenario: Enregistrement depuis la liste des dossiers

- **WHEN** le formulaire a été ouvert depuis l'icône de modification
  d'une carte de la liste (`retour=liste`) et l'utilisateurice clique
  « Enregistrer »
- **THEN** la redirection mène à la liste des dossiers avec le bandeau
  confirmant l'enregistrement, et les données sont bien enregistrées

#### Scenario: Téléphone déjà utilisé

- **WHEN** l'utilisateurice valide un téléphone déjà porté par une
  autre personne
- **THEN** le formulaire est réaffiché avec un message d'erreur sur le
  champ téléphone et aucune donnée n'est modifiée

#### Scenario: Rétrogradation d'une cliente refusée

- **WHEN** la personne du dossier est cliente
  (`date_passage_client` renseignée) et l'utilisateurice valide le
  statut « prospect »
- **THEN** le formulaire est réaffiché avec un message d'erreur sur le
  champ statut et le statut reste « client »

#### Scenario: Prestation ou détail inconnu créé

- **WHEN** l'utilisateurice saisit un nom ou un détail de prestation
  absent du référentiel
- **THEN** la valeur est créée automatiquement à l'enregistrement et
  la prestation du dossier référence le couple (nom, détail)

#### Scenario: Origine vérifiée

- **WHEN** une requête POST d'enregistrement provient d'une origine
  inconnue
- **THEN** la requête est refusée comme toute écriture, sans
  modification des données

#### Scenario: Annulation depuis l'écran du dossier

- **WHEN** le formulaire a été ouvert depuis l'icône de modification
  ✏️ de l'écran du dossier et l'utilisateurice clique « Annuler »
  (ou « Fermer »)
- **THEN** elle revient à l'écran du dossier

#### Scenario: Annulation depuis la liste des dossiers

- **WHEN** le formulaire a été ouvert depuis l'icône de modification
  d'une carte de la liste et l'utilisateurice clique « Annuler »
  (ou « Fermer »)
- **THEN** elle revient à la liste des dossiers
- **AND** le formulaire réaffiché après une erreur d'enregistrement
  conserve ce retour contextuel

### Requirement: Prestation du dossier (entité nom + détail)

La prestation est une entité porteuse du couple (nom, détail) : chaque
couple est une ligne unique du référentiel prestation (un nom sans
détail reste une ligne valide). Le dossier référence ce couple — la
prestation du dossier porte elle-même son détail, indépendamment des
événements. La carte de dossier et l'en-tête de l'écran du dossier
affichent le nom et le détail de la prestation du dossier. Les
événements référencent le même couple : la prestation d'un événement
est le couple (nom, détail) saisi. Une migration idempotente au
démarrage transforme les données existantes : chaque événement reçoit
le couple (sa prestation, son détail), chaque dossier reçoit le couple
formé de sa prestation et du dernier détail connu de ses événements,
et le référentiel `detail_prestation` est supprimé au profit des
couples ; un second démarrage ne modifie rien.

#### Scenario: Affichage du détail depuis la prestation du dossier

- **WHEN** la prestation du dossier est le couple (« Mariage »,
  « Château ») alors qu'aucun événement du dossier ne porte ce détail
- **THEN** la carte et l'en-tête du dossier affichent
  « Mariage — Château »

#### Scenario: Modification du détail sans événement

- **WHEN** l'utilisateurice modifie le détail de la prestation d'un
  dossier depuis le formulaire de modification
- **THEN** l'affichage du dossier reflète le nouveau détail sans
  qu'aucun événement ne soit créé ou modifié

#### Scenario: Migration des événements existants

- **WHEN** l'application démarre sur une base dont un événement porte
  la prestation « Mariage » et le détail « Famille »
- **THEN** l'événement référence le couple (« Mariage », « Famille »)
  de la table prestation et le référentiel `detail_prestation`
  n'existe plus

#### Scenario: Migration idempotente

- **WHEN** l'application démarre une seconde fois sur la même base
- **THEN** aucune donnée de prestation n'est modifiée

## MODIFIED Requirements

### Requirement: Étiquette du type de personne (prospect / client)

Le type de la personne (statut stocké sur la personne : « prospect »
ou « client », voir le requirement « Statut porté par la personne »)
s'affiche sous forme d'étiquette (badge) dans la liste des dossiers et
dans l'en-tête de l'écran du dossier. La couleur de l'étiquette dépend
du statut et provient exclusivement de la palette de la charte
graphique : « client » en nuances de vert, « prospect » en nuances de
jaune. Un statut inconnu ou vide s'affiche dans une étiquette neutre
avec le libellé « statut inconnu ».

#### Scenario: Prospect dans la liste des dossiers

- **WHEN** la carte d'un dossier dont la personne est « prospect » est
affichée
- **THEN** le statut apparaît dans une étiquette de classe
  `badge-prospect` portant le libellé « prospect »
- **AND** aucune autre couleur que les nuances de jaune de la palette
  (fond #F1E3A1, bord #DAB941, texte #353F38) n'est utilisée

#### Scenario: Client dans la liste des dossiers

- **WHEN** la carte d'un dossier dont la personne est « client » est
affichée
- **THEN** le statut apparaît dans une étiquette de classe `badge-client`
  portant le libellé « client »
- **AND** aucune autre couleur que les nuances de vert de la palette
  (fond #E8E6D0, bord #ABA857, texte #475836) n'est utilisée

#### Scenario: Statut dans l'en-tête du dossier

- **WHEN** l'écran du dossier est affiché
- **THEN** l'en-tête porte une étiquette du type de la personne, de la
  même classe de badge que dans la liste (`badge-prospect` ou
  `badge-client`), aux côtés de l'étiquette « État »

#### Scenario: Statut inconnu

- **WHEN** la personne d'un dossier n'a aucun statut stocké
- **THEN** la carte et l'en-tête du dossier affichent une étiquette au
  style neutre (sans classe de couleur) avec le libellé
  « statut inconnu »

#### Scenario: Cohérence de la charte graphique

- **WHEN** une étiquette de type de personne est affichée
- **THEN** toutes ses couleurs (fond, bordure, texte) appartiennent à
  la palette officielle (jaune #ECD981 et nuances, vert #879675 et nuances,
  vert clair #D1CF95 et nuances, sapin #353F38 et nuances, beige
  #F4F2ED et nuances, bleu #C1D3CE et nuances)

### Requirement: Statut « client » définitif (cycle de vie prospect → client)

La personne porte son statut stocké (« prospect » ou « client ») ; les
événements ne portent plus de statut (la colonne disparaît de la table
des événements, le champ « Statut » du formulaire d'événement est
retiré — voir la capability `saisie-suivi`). Le statut évolue par :

- le **passage client automatique** : dès que `date_passage_client`
  est renseignée (règles existantes du cycle de vie), le statut stocké
  devient « client » — le passage en client est définitif, une cliente
  ne redevient jamais « prospect » ;
- la **modification manuelle** depuis le formulaire de modification
  d'un dossier (voir le requirement « Formulaire de modification
  d'un dossier (hors événements) »), sous la même règle de
  définitivité.

À la migration, chaque personne reçoit le statut de son dernier
événement (ou « client » si `date_passage_client` est renseignée)
avant que la colonne ne soit supprimée. Les classes et couleurs des
étiquettes (`badge-client`, `badge-prospect`, statut inconnu) sont
inchangées.

#### Scenario: Cliente malgré un dernier événement « prospect »

- **WHEN** une personne a `date_passage_client` renseignée alors que
  son dernier événement portait `statut_contact = "prospect"` avant la
  migration
- **THEN** son statut stocké et affiché est « client »

#### Scenario: Prospect tant qu'aucun passage client

- **WHEN** une personne n'a pas de `date_passage_client` et son
  dernier événement portait `statut_contact = "prospect"` avant la
  migration
- **THEN** son statut stocké et affiché est « prospect »

#### Scenario: Passage client automatique

- **WHEN** un dossier abouti fait passer une personne cliente
  (`date_passage_client` renseignée automatiquement)
- **THEN** le statut stocké de la personne devient « client »

#### Scenario: Migration du statut vers la personne

- **WHEN** l'application démarre sur une base dont les événements
  portent encore `statut_contact_id`
- **THEN** chaque personne reçoit le statut de son dernier événement
  (ou « client » si elle est déjà cliente) dans sa colonne de statut
  stocké, puis la colonne `statut_contact_id` disparaît des événements

### Requirement: Bouton « + Dossier » (R1)

Le bouton principal de l'écran « Evénements » est « + Dossier ». Il ouvre
un formulaire composite en trois blocs : personne, prestation, premier
événement obligatoire.

- **Personne** : si elle existe déjà, ses informations (téléphone,
  email, statut stocké) remontent automatiquement dans les champs
  dès que le nom est reconnu (voir le requirement « Remontée
  automatique des informations d'une personne connue ») ; à la
  validation, un téléphone ou un email non vide met à jour ses
  coordonnées, un champ vide les laisse inchangées. Si elle est
  nouvelle, les champs nom, téléphone, email et statut
  (prospect ou client) sont saisis et enregistrés. Le champ statut
  alimente le statut stocké de la personne.
- **Prestation** : le nom se choisit dans le référentiel ; une valeur
  inconnue déclenche la saisie guidée du détail. Le couple (nom, détail)
  est enregistré sur le dossier.
- **Premier événement (obligatoire)** : date (défaut : date du jour),
  action du contact (défaut : Demande), canal du contact (vide par défaut),
  provenance (vide par défaut), action photographe, canal de réponse,
  commentaire. Les validations actuelles s'appliquent (listes fermées,
  origine vérifiée).

À la validation, le dossier est créé avec la prestation et la date du
premier événement, l'événement y est rattaché, et l'utilisateurice est
redirigée vers l'écran du dossier.

#### Scenario: Personne nouvelle avec premier événement

- **WHEN** « + Dossier » est validé avec une personne inconnue, une
  prestation nouvelle et le premier événement complet
- **THEN** la personne, le dossier et l'événement sont créés et liés, et
  l'écran du dossier s'affiche

#### Scenario: Personne existante réutilisée

- **WHEN** la personne saisie existe déjà
- **THEN** le dossier est créé pour cette personne, et un téléphone ou
  un email non vide saisit dans le formulaire met à jour ses
  coordonnées

#### Scenario: Coordonnées vides pour une personne existante

- **WHEN** « + Dossier » est validé pour une personne existante avec
  les champs téléphone et email vides (ou telle quelle remontés puis
  laissés vides)
- **THEN** les coordonnées enregistrées de la personne restent
  inchangées

#### Scenario: Téléphone d'une autre personne refusé

- **WHEN** « + Dossier » est validé pour une personne existante avec un
  téléphone porté par une autre personne
- **THEN** le formulaire est réaffiché avec une erreur sur le champ
  téléphone, aucun dossier n'est créé

#### Scenario: Premier événement obligatoire

- **WHEN** « + Dossier » est validé sans premier événement
- **THEN** le formulaire est réaffiché avec un message d'erreur, aucun
  dossier n'est créé

#### Scenario: Statut d'une personne nouvelle

- **WHEN** « + Dossier » est validé avec une personne inconnue et le
  statut « client »
- **THEN** la personne créée a pour statut stocké « client » et le
  premier événement n'enregistre aucun statut

### Requirement: Filtres de la liste des dossiers (R2-R6)

Le champ « Personne… », le bouton « Filtrer » et le lien « Effacer les
filtres » conservent leur fonctionnalité et restent toujours visibles.
Les autres filtres sont masqués par défaut ; un bouton « Filtres avancés »
les révèle et ajoute des filtres complémentaires couvrant le reste des
champs des personnes (téléphone, email, statut — lus sur la personne),
des prestations (nom, détail — lus sur la prestation du dossier) et
des événements (action, canal, provenance, action photographe,
canal de réponse, commentaire, état du dossier). Les filtres s'appliquent
aux dossiers.

#### Scenario: Filtres de base visibles seuls

- **WHEN** la liste est affichée sans action
- **THEN** seuls « Personne… », « Filtrer » et « Effacer les filtres »
  sont visibles

#### Scenario: Filtres avancés révélés

- **WHEN** l'utilisateurice clique sur « Filtres avancés »
- **THEN** les filtres complémentaires apparaissent et le filtrage
  s'applique aux dossiers ; l'état déplié est conservé après « Filtrer »

#### Scenario: Filtres statut et détail lus sur le dossier

- **WHEN** l'utilisateurice filtre par statut « client » et par détail
  « Famille »
- **THEN** la liste ne garde que les dossiers dont la personne a le
  statut stocké « client » et dont la prestation du dossier porte le
  détail « Famille », quel que soit le statut ou le détail de leurs
  événements
