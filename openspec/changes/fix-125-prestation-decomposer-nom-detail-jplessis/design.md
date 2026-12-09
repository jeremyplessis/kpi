# Design

## Context

Voir `proposal.md` pour la motivation. État actuel pertinent :

- depuis le change 98, la table `prestation` stocke des **couples**
  (nom, détail) : un couple par ligne, index unique
  `(nom, COALESCE(detail, ''))` ; le référentiel `detail_prestation`
  n'existe plus ;
- la page « Listes » gère ces couples comme des valeurs fusionnées :
  libellé « Nom — Détail », ajout et renommage par un champ texte
  unique (`analyser_libelle_couple`), compteur d'utilisation par
  couple ;
- les formulaires de dossier ont déjà deux champs séparés « Nom » et
  « Détail », alimentés par les valeurs distinctes des couples
  (`lister_noms_prestation`, `lister_details_prestation`) ;
- le socle des valeurs obligatoires (117, `obligatoires.py`) garantit
  des lignes actives par référentiel, traçées par identité dans
  `parametre` ; la prestation « non définie » est un couple sans
  détail ;
- les déroulantes des formulaires proposent une option vide « — » en
  première position (macro `champ_select`).

Le choix de l'utilisatrice est arrêté : **les couples restent le
modèle de stockage**, sans changement de schéma ni migration ; seule la
gestion des valeurs est décomposée.

## Goals / Non-Goals

**Goals :**

- Décomposer la gestion des prestations de la page « Listes » en deux
  listes (noms, détails) dérivées des couples.
- Renommage et retrait propagés à tous les couples portant la valeur.
- Valeur « non défini » toujours présente dans les détails, protégée
  contre le retrait, proposée par les déroulantes à la place de
  l'option vide.

**Non-Goals :**

- Revenir au modèle à deux référentiels `prestation` +
  `detail_prestation` (choix écarté par l'utilisatrice).
- Changer le schéma SQLite ou migrer des données.
- Toucher au moteur KPI, aux filtres ou aux affichages des dossiers
  (le nom seul reste affiché pour une prestation sans détail).
- Rendre « non défini » renommable.

## Decisions

### D1 — Valeurs décomposées dérivées des couples, pas de table

Les noms = `SELECT DISTINCT nom` des couples actifs ; les détails =
`SELECT DISTINCT detail` des couples actifs (hors NULL), toujours
complétés par « non défini ». Ajouter un nom crée le couple (nom, NULL) ;
ajouter un détail se fait avec son nom (formulaire à deux champs), ce qui
crée le couple correspondant. Un nom sans détail reste une ligne valide
(98 inchangé).

*Alternative rejetée* : réintroduire une table `detail_prestation` —
chosen against par l'utilisatrice (changement de schéma, migration
lourde, incohérence avec le stockage par couple des événements et
dossiers). *Conséquence assumée* : un détail ne peut pas exister sans
être porté par au moins un couple actif ; il disparaît de la liste
quand tous ses couples sont retirés.

### D2 — « non défini » : pseudo-valeur de l'absence de détail

« non défini » n'est **pas** une ligne de `prestation` : il dénote
`detail IS NULL` (ou vide). Il est ajouté en tête de la liste des
détails et des déroulantes par le code, marqué obligatoire. Aucune
amorçage en base : l'absence de détail existe par construction.

- Compteur d'utilisation : nombre d'événements et de dossiers
  référençant un couple sans détail.
- Renommage refusé (contrairement aux autres obligatoires, renommables
  par identité — 117) : il n'y a pas de ligne à renommer, et le libellé
  est purement présentation.
- Dans les formulaires de dossier, l'option vide « — » de la déroulante
  « Détail » est remplacée par « non défini » ; la valeur postée
  « non défini » est normalisée en absence de détail (None) côté
  routes, en amont de la résolution du couple.

*Alternative rejetée* : stocker littéralement « non défini » en colonne
`detail` — créerait des doublons de couples (« Mariage », NULL) /
(« Mariage », « non défini ») et polluerait les affichages
« Nom — Détail ».

### D3 — Propagation du renommage et du retrait aux couples

- `renommer` d'un nom (resp. d'un détail) : `UPDATE prestation SET
  nom = ? WHERE nom = ?` (resp. `detail`) sur **tous** les couples,
  actifs et inactifs — garder les inactifs cohérents évite les
  collisions d'unicité à la réactivation. Refus si un couple cible
  existe déjà (collision `(nouveau, détail)`), base inchangée.
- `retirer` d'un nom (resp. d'un détail) : refus si le compteur
  d'utilisation cumulé des couples porteurs est non nul (garde-fou
  repository + route web, comme D75) ; sinon `actif = 0` sur tous les
  couples actifs porteurs.
- Les couples restants de l'autre dimension ne sont pas touchés :
  retirer le détail « Grossesse » laisse « Séance » actif via ses
  autres couples.

Les routes existantes `/listes/ajouter`, `/listes/renommer`,
`/listes/retirer` sont réutilisées avec un discriminant de liste
(`prestation` pour les noms, `detail_prestation` pour les détails),
plutôt que de nouvelles URLs : la table `detail_prestation` n'existe
pas en base, la clé ne sert qu'à router la demande.

### D4 — Comptage de l'utilisation par valeur décomposée

Le compteur d'une valeur décomposée additionne les utilisations
(événements via `suivi_activite.prestation_id`, dossiers via
`dossier.prestation_id`) de tous les couples portant cette valeur —
même mécanique que `COLONNES_UTILISATION` actuel, généralisé à un
ensemble de couples.

### D5 — Garde-fou du séparateur « — » dans le nom

Le champ « Nom » refuse une valeur contenant « — » (message
explicite) : le libellé d'affichage « Nom — Détail » resterait
ambigu sinon. Le champ « Détail » applique la même règle pour
symétrie. `analyser_libelle_couple` disparaît du chemin web (il
reste utilisé par l'import du classeur, qui lit des valeurs
fusionnées).

## Risks / Trade-offs

- [Un détail seul ne peut pas être pré-créé] → inhérent au modèle
  couple choisi ; l'aide de la page « Listes » explique qu'un détail
  se crée avec son nom.
- [Retirer un nom masque des détails encore utilisés par d'autres
  noms] → faux : les listes dérivent des couples **actifs**, retirer
  le nom « Séance » ne retire que ses couples ; « Famille » reste
  listée tant qu'un couple actif la porte.
- [Renommage massif en une transaction] → exécuté dans la transaction
  existante de la route (valider/annuler) ; une collision annule tout,
  rien n'est à moitié renommé.
- [« non défini » posté par une requête forgée dans un autre champ] →
  la normalisation D2 est appliquée côté serveur dans la lecture des
  valeurs de formulaire, pas dans le gabarit.

## Migration Plan

Aucune migration : pas de changement de schéma, pas de passe de
données. Le déploiement est le remplacement du code. Retour arrière :
restaurer la version précédente (la sauvegarde horodatée de la base —
110 — n'est pas nécessaire, aucune donnée n'est modifiée au démarrage).
