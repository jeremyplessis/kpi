# Design

## Context

La base est un fichier SQLite unique ouvert par `BaseDonnees`
(`src/kpi/bdd/connexion.py`) : à chaque construction, `_creer_schema()` puis
`_migrer_schema()` s'exécutent — idempotents, rejoués à chaque ouverture de
connexion, y compris à chaque requête HTTP (`routes.py:310`). Au démarrage du
serveur, deux passes de correction de données sont rejouées :
`_rattacher_orphelins()` et `_reprendre_cycle_vie()`
(`src/kpi/web/routes.py`), déléguées à `DossierRepository`
(`src/kpi/bdd/modeles.py`). Voir proposal.md pour la motivation.

Conséquence directe : le déclenchement de la sauvegarde ne peut pas être
« à chaque exécution des passes » (une requête HTTP crée une connexion, donc
une passe) — il doit être conditionné à la détection d'une **modification
effective**, sinon la rotation de 7 serait épuisée en quelques clics.

## Goals / Non-Goals

**Goals :**

- Sauvegarder l'état exact du fichier avant toute modification effective du
  schéma ou correction automatique de données.
- Déclencher la sauvegarde le moins souvent possible (zéro sauvegarde sur
  une base déjà à jour).
- Rotation autonome, sans configuration, conservant au plus 7 copies.

**Non-Goals :**

- Pas de commande de restauration : le fichier copié est une base SQLite
  complète, la restauration est un remplacement manuel de fichier.
- Pas de sauvegarde des écritures utilisateur (formulaires) : elles ne sont
  ni automatiques ni idempotentes, elles relèvent d'une stratégie de
  sauvegarde distincte.
- Pas de sauvegarde déclenchée par les outils manuels
  (`outils/import_initial.py`, `outils/rattacher_dossiers.py`) : pilotés
  explicitement par l'utilisatrice.

## Decisions

### D1 — Détection préalable, pas de détection a posteriori

La copie doit refléter l'état **avant** modification : elle ne peut pas être
décidée en comparant un état avant/après. La détection est donc une passe
en **lecture seule** qui évalue, avant toute écriture, les mêmes conditions
que les migrations :

- tables et index du schéma absents de `sqlite_master` ;
- colonnes ajoutées par les migrations (`ordre_saisie`, coordonnées,
  `dossier_id`, colonnes de fermeture, `statut_contact_id` sur
  `personne`) ;
- reconstruction `prestation` (colonne `detail` absente) ;
- passe de données 98 (anciennes colonnes `statut_contact_id` /
  `detail_prestation_id` encore présentes sur `suivi_activite` — la
  table `detail_prestation` seule n'est pas une condition : la passe
  ne s'exécuterait pas, une sauvegarde serait créée à chaque
  ouverture).

*Alternative rejetée* : sauvegarder à chaque construction de `BaseDonnees`
— une sauvegarde par requête HTTP épuise la rotation en 7 requêtes.

*Risque assumé* : la liste des conditions doit évoluer avec les migrations
futures. C'est le contrecoût de la sauvegarde préalable ; le projet n'a
qu'un point de migration unique (`_migrer_schema`), la liste reste au
même endroit.

### D2 — Sauvegarde dans `BaseDonnees`, avant la première écriture

`sqlite3.connect()` ne modifie pas le fichier d'une base existante et les
`PRAGMA table_info` / `SELECT` sur `sqlite_master` n'écrivent pas : la
séquence sûre est donc **connecter → détecter (lecture) → copier si besoin →
migrer**. Pas besoin de fermer la connexion pour copier : aucun journal
n'existe tant qu'aucune écriture n'a eu lieu (journal mode par défaut). Si
le fichier n'existe pas avant le `connect`, aucune sauvegarde n'est tentée
(rien à préserver).

La copie utilise `shutil.copy2` (copie binaire + métadonnées). Le nom :
`<nom-base>.sauvegarde-<AAAA-MM-JJTHH-MM-SS>` à côté de la base, par
exemple `kpi.sqlite3.sauvegarde-2026-12-07T15-30-45`. Le format ISO
tronqué garantit que l'ordre lexicographique du nom est l'ordre
chronologique.

### D3 — Détection des passes de données par comptage sans écriture

Chaque passe a une précondition comptable en lecture seule, ajoutée à
`DossierRepository` (pattern Repository respecté, pas de SQL ailleurs) :

- orphelins : `SELECT COUNT(*) ... WHERE dossier_id IS NULL` — la passe ne
  crée un dossier que s'il existe au moins un événement orphelin ;
- cycle de vie : réutilisation des deux `SELECT` de
  `reprendre_dossiers_aboutis()` en `SELECT COUNT(*)` (dossiers à fermer,
  personnes à dater).

`routes.py` appelle le comptage **avant** d'ouvrir la connexion d'écriture
de la passe ; si le compte est non nul, la sauvegarde est prise, puis la
passe s'exécute. La sauvegarde est prise par une méthode partagée de
`BaseDonnees` (même nommage, même rotation), appelable sur une connexion
en lecture.

### D4 — Rotation par tri des noms, jamais la base elle-même

La rotation liste les fichiers du dossier parent correspondant au motif
`<nom-base>.sauvegarde-*`, les trie par nom (ordre chronologique garanti
par D2) et supprime les plus anciens au-delà de 7. Le motif inclut le nom
complet de la base : une éventuelle seconde base dans le même dossier a sa
propre rotation, et le fichier actif ne correspond jamais au motif (le
suffixe `.sauvegarde-` ne peut pas apparaître dans son nom).

### D5 — Une seule sauvegarde par lancement (amendement test manuel)

Le premier test manuel a montré le défaut : un lancement qui enchaîne
migration de schéma, rattachement des orphelins puis reprise du cycle de
vie crée trois sauvegardes rapprochées — trois témoins d'un même état
antérieur, du bruit pour l'utilisatrice. La sauvegarde est donc
**fusionnée par lancement** : `BaseDonnees.sauvegarder_une_fois()` garde
un registre des chemins déjà sauvegardés **du processus** (attribut de
classe, clé = chemin résolu) ; la première modification effective du
lancement prend le témoin de l'état antérieur au lancement, les
suivantes n'en prennent plus. Un lancement ultérieur (nouveau
processus, registre vide) qui modifie à nouveau en prend une nouvelle.

*Sûreté* : dans un même processus, le code ne change pas — aucune
migration ne peut « apparaître » après le démarrage, et les passes de
correction de données ne s'exécutent qu'au démarrage, avant que le
serveur n'écoute. Le témoin unique reflète donc toujours l'état
antérieur au lancement. Le registre est marqué **après** une copie
réussie : un échec laisse la modification bloquée (D6) et le
déclenchement possible à nouveau.

### D6 — Échec de sauvegarde : bloquer la modification

Si la copie échoue (disque plein, permissions), la modification
automatique ne s'exécute pas : une exception explicite remonte et le
démarrage s'arrête avec un message clair. Préserver l'état actuel vaut
mieux qu'une migration non sauvegardée — l'application ne démarre jamais
en ayant modifié la base sans témoin. La rotation, en revanche, est au
mieux-effort : un échec de suppression d'une ancienne sauvegarde est
journalisé sans bloquer.

## Risks / Trade-offs

- [La détection diverge des migrations futures] → La détection vit dans
  `connexion.py` juste à côté de `_migrer_schema` ; toute nouvelle migration
  ajoute sa condition au même endroit, et les tests couvrent chaque
  condition par une base artificielle en état pré-migration.
- [Copie non atomique si le process meurt pendant `copy2`] → Fenêtre d'une
  copie de fichier local de quelques Mo ; la sauvegarde partielle est
  identifiable par sa taille (fichier tronqué) et la rotation l'éliminera
  au bout de 7 passes → retenu : copie vers un nom temporaire
  (`<nom-base>.sauvegarde-tmp`) puis `os.replace` vers le nom horodaté,
  ce qui rend la sauvegarde visible et complète d'un seul tenant.
- [7 sauvegardes peuvent couvrir peu d'incidents si deux passes se
  déclenchent en cascade] → C'est le choix de l'utilisatrice (7) ; les
  déclenchements sont rares par construction (uniquement lors d'une mise
  à jour effective).
- [Comptage puis passe : la base peut changer entre les deux] → Au
  démarrage de l'application, aucune écriture utilisateur n'est concurrente
  (le serveur n'écoute pas encore). L'écart est théorique.

## Migration Plan

Pas de migration de schéma : le mécanisme est purement additionnel. Au
premier démarrage suivant le déploiement, la base existante est déjà à
jour → aucune sauvegarde n'est créée. Rollback : retirer le code ; les
éventuelles sauvegardes restent des fichiers inertes que l'utilisatrice
supprime manuellement.
