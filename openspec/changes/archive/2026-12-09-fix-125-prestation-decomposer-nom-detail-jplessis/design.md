# Design

## Context

Voir `proposal.md` pour la motivation. État actuel pertinent :

- depuis le change 98, la table `prestation` stocke des **couples**
  (nom, détail) : un couple par ligne, index unique
  `(nom, COALESCE(detail, ''))` ; le référentiel `detail_prestation`
  n'existe plus ;
- la page « Listes » gère ces couples à travers des libellés fusionnés
  « Nom — Détail » (champ d'ajout et de renommage unique,
  `analyser_libelle_couple`) ;
- les formulaires de dossier comportent aujourd'hui deux déroulantes
  séparées (nom, détail) alimentées par les valeurs distinctes des
  couples ;
- le socle des valeurs obligatoires (117, `obligatoires.py`) garantit
  des lignes actives par référentiel, traçées par identité dans
  `parametre` ; la prestation « non définie » est un couple sans
  détail ;
- `libelle_couple(nom, détail)` compose déjà le libellé lisible
  « Nom — Détail » (ou le nom seul).

Le choix de l'utilisatrice est arrêté : **les couples restent le
modèle de stockage** (aucun changement de schéma, aucune migration) ;
la décomposition nom/détail s'exprime dans la **présentation** (colonnes
de la page « Listes », champs d'ajout et de correction) et la sélection
sur les dossiers se fait sur une **liste unique de prestations**.

## Goals / Non-Goals

**Goals :**

- Section unique « Prestations » sur la page « Listes » : une ligne
  par prestation, colonnes « Nom », « Détails » (« non défini » pour
  l'absence) et « Utilisée par ».
- Correction d'une prestation (✏️) : nom et détail de la ligne
  sélectionnée, cette ligne seulement.
- Retrait par prestation, refusé si utilisée ; prestation obligatoire
  protégée.
- Ajout en deux champs (nom requis, détail optionnel).
- Déroulante unique « Prestation » sur les formulaires de dossier,
  avec libellé calculé « Nom — Détails » ou « Nom » seul.

**Non-Goals :**

- Revenir au modèle à deux référentiels `prestation` +
  `detail_prestation` (choix écarté par l'utilisatrice).
- Changer le schéma SQLite ou migrer des données.
- Propager la correction d'un nom ou d'un détail aux autres
  prestations (comportement explicitement écarté : la correction porte
  sur la prestation sélectionnée).
- Toucher au moteur KPI, aux filtres ou aux affichages des dossiers
  (le nom seul reste affiché pour une prestation sans détail).

## Decisions

### D1 — Une section « Prestations », une ligne par couple, deux colonnes

La page « Listes » énumère les couples actifs (nouvelle méthode de
lecture du repository retournant nom et détail de chaque prestation)
et les affiche en colonnes décomposées : « Nom », « Détails »,
« Utilisée par » (le compteur existant par couple), actions. La
valeur obligatoire « non définie » y apparaît avec son badge, son
bouton « Retirer » grisé. L'ancienne présentation fusionnée
(champ unique « Nom — Détail ») disparaît au profit de champs
décomposés partout (ajout et correction).

*Alternative rejetée* : deux listes dérivées (noms distincts /
détails distincts) — présentation écartée par l'utilisatrice au test
manuel ; la ligne par prestation montre directement chaque
combinaison et son utilisation.

### D2 — « non défini » : pseudo-valeur de l'absence de détail

« non défini » n'est **pas** une ligne de `prestation` : il dénote
`detail IS NULL` (ou vide). Il est affiché dans la colonne « Détails »
des prestations sans détail, proposé en première option du champ
détail du formulaire de correction (où le choisir normalise le détail
en absence), et il ne se renomme ni ne se retire — il n'y a pas de
ligne à modifier. Aucun amorçage en base n'est nécessaire.

*Alternative rejetée* : stocker littéralement « non défini » en colonne
`detail` — créerait des doublons de couples (« Mariage », NULL) /
(« Mariage », « non défini ») et polluerait les libellés calculés.

### D3 — Correction et retrait par prestation

- Correction (✏️) : l'icône, surlignée au survol comme le crayon des
  dossiers (pastille bleue, 114), **ouvre un écran dédié**
  (`GET /listes/prestation/modifier`, 404 si la prestation est
  inconnue) — aucune zone dépliée dans la page « Listes ». Le
  formulaire de l'écran envoie l'identité de la prestation (ancien
  nom, ancien détail) et les nouvelles valeurs (nom, détail) ; le
  repository met à jour **la ligne du couple** — refus si la
  prestation cible existe déjà (collision d'unicité), refus d'un nom
  vide ou contenant le séparateur. Le détail « non défini » est
  normalisé en absence avant l'appel.
- Retrait : par prestation, avec les garde-fous existants —
  `ValeurUtiliseeError` si le compteur du couple est non nul,
  `ValeurObligatoireError` pour « non définie » (résolue par identité,
  117) ; désactivation (`actif = 0`) de la seule ligne du couple.
- Les routes existantes `/listes/ajouter`, `/listes/renommer`,
  `/listes/retirer` sont réutilisées avec le discriminant
  `prestation` : l'ajout porte deux champs, la correction quatre
  (ancien nom/détail, nouveau nom/détail), le retrait l'identité de la
  prestation.

### D4 — Sélection unique sur les dossiers, libellé calculé

Les formulaires de dossier (création et modification) proposent une
seule déroulante « Prestation » listant les prestations actives avec
leur libellé calculé par `libelle_couple` : « Nom — Détails » si les
deux sont définis, « Nom » seul sinon — jamais « Nom — non défini ».
La valeur postée est ce libellé, décomposé côté serveur pour retrouver
le couple (`analyser_libelle_couple`, déjà utilisé par l'import). La
pré-sélection d'une modification reprend le libellé du couple courant.
L'option vide « — » subsiste pour l'absence de choix là où la
prestation n'est pas obligatoire.

*Conséquence assumée* : composer un couple inédit (nouveau nom ou
nouvel détail) depuis un formulaire de dossier n'est plus possible —
la création d'une prestation passe par la page « Listes » (ajout en
deux champs). Les déroulantes étant des listes fermées, c'était déjà
le cas de fait.

### D5 — Garde-fou du séparateur « — » dans le nom et le détail

Les champs « Nom » et « Détail » (ajout et correction) refusent une
valeur contenant « — » (message explicite) : le libellé calculé
« Nom — Détail » resterait ambigu sinon. `analyser_libelle_couple`
reste réservé aux libellés issus de l'import du classeur et de la
déroulante des dossiers, jamais d'un champ libre.

## Risks / Trade-offs

- [Composer une prestation inédite depuis un dossier] → passe par la
  page « Listes » ; l'aide de la page le documente.
- [Libellé d'une prestation dont le nom ou le détail contiendrait
  « — »] → impossible : le garde-fou D5 l'interdit à l'ajout comme à
  la correction ; l'import initial historique reste toléré en lecture
  (données existantes).
- [Correction en une transaction] → exécutée dans la transaction de la
  route (valider/annuler) ; une collision annule tout, rien n'est à
  moitié corrigé.

## Migration Plan

Aucune migration : pas de changement de schéma, pas de passe de
données. Le déploiement est le remplacement du code. Retour arrière :
restaurer la version précédente (la sauvegarde horodatée de la base —
110 — n'est pas nécessaire, aucune donnée n'est modifiée au démarrage).
