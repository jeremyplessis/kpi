# Design: Modélisation des contacts et des dossiers (D2)

## Vue d'ensemble

Trois évolutions du schéma SQLite, toutes avec migration idempotente dans `_migrer_schema()` (même pattern que `ordre_saisie`) :

1. `personne.telephone`, `personne.email` — coordonnées structurées.
2. Table `dossier` + `suivi_activite.dossier_id` — un dossier = une demande et ses événements.
3. `personne.date_passage_client` — historisation du statut.

## Décisions techniques

### 1. Coordonnées de la personne (B1)

```sql
ALTER TABLE personne ADD COLUMN telephone TEXT;  -- si absent
ALTER TABLE personne ADD COLUMN email TEXT;      -- si absent
```

`PersonneRepository` :
- `obtenir_ou_creer(nom, telephone=None, email=None)` — les coordonnées sont renseignées à la création si fournies, ignorées si la personne existe déjà (on ne les écrase pas).
- `definir_coordonnees(id, telephone, email)` — mise à jour explicite.
- `obtenir(id)` retourne nom + coordonnées (nouvelle méthode ou dataclass `Personne`).

Saisie : dans `saisie.html`, quand le champ `personne` ne correspond à aucune personne existante, deux champs optionnels « Téléphone » et « Email » sont proposés (visibles uniquement dans ce cas, via un flag passé au template ou toujours visibles mais sans effet si la personne existe). À l'enregistrement, si la personne est créée, ses coordonnées sont enregistrées avec.

### 2. Table `dossier` (B4)

```sql
CREATE TABLE IF NOT EXISTS dossier (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    personne_id INTEGER NOT NULL REFERENCES personne(id),
    prestation_id INTEGER REFERENCES prestation(id),
    date_ouverture TEXT NOT NULL,          -- date de la demande d'ouverture
    libelle TEXT                           -- ex. « Mariage 12/09/2026 », optionnel
);
ALTER TABLE suivi_activite ADD COLUMN dossier_id INTEGER REFERENCES dossier(id);  -- si absent
CREATE INDEX IF NOT EXISTS idx_suivi_dossier ON suivi_activite(dossier_id);
CREATE INDEX IF NOT EXISTS idx_dossier_personne ON dossier(personne_id);
```

Règles métier :
- **Ouverture** : à l'enregistrement d'un événement dont `action_public` ∈ {Demande, Réservation}, si aucun `dossier_id` n'est fourni, un dossier est créé automatiquement (`date_ouverture` = date de l'événement, `prestation_id` = prestation de l'événement) et l'événement y est rattaché.
- **Rattachement** : un événement sans action de demande et sans `dossier_id` explicite est rattaché au **dossier ouvert le plus récent** de la personne. Un dossier est « ouvert » tant qu'aucun de ses événements n'a `action_public = Refus` ni `action_photographe = Confirmation` (clôture). Si aucun dossier ouvert, `dossier_id` reste NULL.
- **Modification manuelle** : le champ dossier reste modifiable dans le formulaire (liste déroulante des dossiers de la personne).
- **Suppression** : supprimer un dossier ne supprime pas les événements (`dossier_id` passe à NULL via `ON DELETE SET NULL` — à confirmer, ou laisser la FK sans action et interdire la suppression d'un dossier référencé).

`EvenementSuivi` gagne un champ `dossier_id: int | None`. `SuiviRepository.ajouter()` applique les règles d'ouverture/rattachement. Nouvelle méthode `DossierRepository` (dans `modeles.py`) : `creer()`, `ouvert_pour(personne_id)`, `lister_par_personne()`.

Restitution : la liste de saisie affiche le dossier ; une vue « parcours par dossier » regroupe les événements d'un dossier dans l'ordre de saisie (utilisé plus tard pour les stats par dossier).

### 3. Date de passage client (B5)

```sql
ALTER TABLE personne ADD COLUMN date_passage_client TEXT;  -- si absent
```

À l'enregistrement d'un événement avec `statut_contact = "client"`, si `personne.date_passage_client IS NULL`, le renseigner avec la date de l'événement (format ISO, comme `suivi_activite.date`).Jamais écrasé ensuite.

## Fichiers impactés

| Fichier | Modification |
|---|---|
| `src/kpi/bdd/connexion.py` | `dossier` dans `SCHEMA` + migrations idempotentes (colonnes + index) |
| `src/kpi/bdd/modeles.py` | `DossierRepository`, `PersonneRepository` (coordonnées, date_passage_client), `SuiviRepository` (règles dossier) |
| `src/kpi/suivi.py` | `EvenementSuivi.dossier_id` |
| `src/kpi/web/routes.py` | Saisie coordonnées + dossier, pré-remplissage dossier ouvert |
| `src/kpi/web/gabarits/saisie.html` | Champs téléphone/email (personne nouvelle), liste dossiers |
| `tests/test_bdd.py`, `tests/test_web.py` | Migrations idempotentes, règles dossier, date_passage_client |
| `openspec/specs/contacts-dossiers/spec.md` | Nouvelle capability (sync depuis le delta) |

## Compatibilité

- Bases existantes : migrations appliquées à l'ouverture, `dossier_id` NULL partout au départ, aucun événement perd de données.
- Les KPI existants ne changent pas (ils ignorent `dossier_id`).
- L'import Excel continue de fonctionner (dossier créé à la première demande de chaque personne lors du réimport).

---

# Amendement (5 décembre 2026) : refonte de l'écran « Evénements » (R1-R7)

## Vue d'ensemble

L'écran « Evénements » (`/`) passe d'une liste plate d'événements à une
**liste de dossiers**, et la saisie passe par un formulaire « + Dossier »
composite (personne → prestation → premier événement). Le dossier devient
l'unité de navigation : un clic ouvre son écran détaillé avec ses
événements.

## Décisions techniques

### 1. Schéma : fermeture explicite du dossier

```sql
ALTER TABLE dossier ADD COLUMN fermeture_motif TEXT;  -- si absent
ALTER TABLE dossier ADD COLUMN fermeture_date TEXT;   -- si absent
```

- `fermeture_motif` ∈ {`Confirmation`, `Refus`, `Ghost`} (NULL = ouvert).
- **Confirmation / Refus** : toujours déduits des événements (règles
  existantes inchangées) — l'enregistrement d'un événement correspondant
  renseigne les colonnes de fermeture.
- **Ghost** : fermeture **manuelle** uniquement, bouton dédié dans l'écran
  du dossier (`POST /dossier/{id}/fermer-ghost`).
- **Réouverture** : l'ajout d'un événement à un dossier fermé efface les
  colonnes de fermeture (le dossier redevient ouvert). Une fermeture
  précédente par Confirmation/Refus reste consultable via les événements.
- `DossierRepository` : `fermer_ghost()`, `rouvrir_si_ferme()`,
  `etat_affichage()` (voir §2), `est_fige(seuil_alerte_jours)`,
  `est_inactif(seuil_inactivite_jours)`, `compter_alertes()`.

### 2. État du dossier (déduit des événements)

L'état affiché sur une carte se calcule à la lecture, sans colonne :

- dossier fermé → `fermeture_motif` (Confirmation, Refus, Ghost) ;
- dossier ouvert → **dernier événement marquant** dans l'ordre de saisie :
  Réservation, RDV, Devis, Paiement… ; à défaut « Demande » (premier
  événement obligatoire de tout dossier).

**Signaux d'inactivité** (deux seuils indépendants, sans changement
d'état) :

- dossier ouvert sans événement depuis plus de **7 jours**
  (`seuil_alerte_jours`, défaut 7) → **surbrillance** de la carte ;
- dossier ouvert sans événement depuis plus de **30 jours**
  (`seuil_inactivite_jours`, défaut 30, paramètre existant) → badge
  « candidat au ghosting ».

Les deux signaux sont **disjoints** : au-delà du seuil de ghosting, le
badge « candidat au ghosting » remplace la surbrillance et le dossier
quitte la catégorie « sans mouvement » (décompte et vue filtrée).

Les deux seuils sont stockés dans la table `parametre` et modifiables par
l'utilisateurice depuis l'écran « Listes ».

### 2 bis. Système d'alertes

Un bandeau d'alertes discret en tête de l'écran « Evénements » (masqué si
les deux listes sont vides) affiche :

- « X dossiers sans mouvement depuis plus de N jours » (hors candidats
  au ghosting) → lien vers la
  liste filtrée `/?alerte=sans_mouvement` ;
- « Y candidats au ghosting » → lien vers `/?alerte=candidat_ghost`.

Les vues d'alerte sont des filtres présélectionnés de la liste des
dossiers (le paramètre `alerte` se combine avec les autres filtres et la
pagination) ; le bandeau est calculé sur l'ensemble des dossiers ouverts,
indépendamment des filtres courants.

### 3. Bouton « + Dossier » (R1)

Une seule page, trois blocs qui se déplient logiquement (pas de tunnel
multi-pages) :

1. **Personne** : champ nom avec autocomplétion des personnes existantes.
   - Personne existante → coordonnées et statut affichés en lecture seule,
     pas de modification ici.
   - Personne nouvelle → champs nom, téléphone, email, statut
     (prospect/client). Le statut alimente `statut_contact` du premier
     événement ; le statut de la personne reste dérivé (dernier statut
     connu), aucune nouvelle colonne.
2. **Prestation** : sélection du nom dans le référentiel `prestation` ;
   si la valeur saisie n'existe pas, le bloc propose le détail
   (`detail_prestation`, liste des détails existants ou saisie libre).
   Le couple (nom, détail) est enregistré sur le dossier
   (`prestation_id` sur `dossier`, détail conservé sur les événements).
3. **Premier événement (obligatoire)** : date (défaut : jour), action du
   contact (défaut : Demande), canal du contact, provenance, action
   photographe, canal de réponse, commentaire. Validation identique à
   l'écran de saisie actuel (listes fermées, origine vérifiée).

À la validation : dossier créé (`date_ouverture` = date de l'événement),
événement rattaché, redirection vers `/dossier/{id}`.

### 4. Écran du dossier — `/dossier/{id}`

- En-tête : personne (nom, téléphone, email, statut dérivé), prestation
  (nom + détail), état, boutons d'action (« Ajouter un événement »,
  « Ghost », fermeture visible le cas échéant).
- Corps : liste des événements du dossier dans l'ordre de saisie (date,
  actions, canaux, commentaire), avec modifier / supprimer (routes
  existantes réutilisées, dossier présélectionné non modifiable).
- Lien retour vers « Evénements » (liste générale).

### 5. Liste des dossiers (R7) — route `/`

- Requête : dossiers avec `date_dernier_evenement = MAX(suivi_activite.date
  par dossier)` ; tri décroissant ; regroupement par date distincte.
- Rendu : pour chaque date, un en-tête de date suivi d'une ligne
  horizontale (CSS `border-top`) puis les cartes de dossiers de ce groupe ;
  grille CSS (`grid-template-columns: repeat(auto-fill, minmax(...))`)
  bornée à **3 cartes par ligne**.
- Carte : nom de la personne, statut dérivé, prestation (nom + détail),
  état (§2), badge d'inactivité éventuel. Carte cliquable (un seul
  `<a>` englobant, accessible au clavier).
- **Pagination** : 5 dates distinctes par page (paramètre `page` de l'URL
  conservé par les filtres, comme aujourd'hui).
- La liste d'événements plate disparaît de `/` : le détail par événement
  vit dans l'écran du dossier.

### 6. Filtres (R2-R6)

- Toujours visibles : champ « Personne… », bouton « Filtrer », lien
  « Effacer les filtres » — comportements inchangés.
- Masqués par défaut : les filtres actuels statut, action, canal,
  photographe, commentaire. Bouton **« Filtres avancés »** qui les révèle
  (toggle JS sans rechargement + paramètre d'URL `filtres_avances=1`
  conservé par « Filtrer » pour que l'état survive aux partages d'URL).
- Filtres complémentaires ajoutés : téléphone, email, prestation, détail
  de prestation, provenance, état du dossier (ouvert, en cours, fermé,
  ghost…), statut de la personne, plus les vues d'alerte présélectionnées
  (`alerte=sans_mouvement`, `alerte=candidat_ghost`, voir §2 bis).
- Les filtres s'appliquent à la liste des **dossiers** (une personne
  correspond si l'un de ses champs ou de ses événements correspond).

### 7. Rattachement rétroactif des événements orphelins

La migration est **intégrée au démarrage de l'application web**
(`ApplicationWeb._rattacher_orphelins()`, appelée au lancement) :
l'utilisatrice n'a aucune commande à lancer. Le rejeu est idempotent
et rapide (orphelins trouvés via l'index `idx_suivi_dossier`) :

- Parcours des événements `dossier_id IS NULL` par personne, ordre de
  saisie ; rejeu des règles d'ouverture/rattachement : une action
  « Demande » / « Réservation » ouvre un dossier, les événements suivants
  s'y rattachent jusqu'à fermeture (Refus/Confirmation), un nouveau cycle
  ouvre un nouveau dossier.
- Un événement antérieur à toute demande (données du classeur) ouvre un
  dossier « implicite » avec la prestation de l'événement, pour ne perdre
  aucune donnée visible.
- `DossierRepository.rattacher_orphelins()` porte la logique (pattern
  Repository) ; l'outil `outils/rattacher_dossiers.py` reste disponible
  pour un rapport sans écriture (`--dry-run`).

### 8. Paramétrage des seuils d'inactivité

```sql
CREATE TABLE IF NOT EXISTS parametre (
    nom TEXT PRIMARY KEY,
    valeur TEXT NOT NULL
);
```

Deux entrées, éditées depuis l'écran « Listes » (champs numériques +
enregistrement, même mécanisme d'origine vérifiée que le reste des
écritures) :

- `seuil_alerte_jours` (défaut `7`) : surbrillance « sans mouvement » ;
- `seuil_inactivite_jours` (défaut `30`) : badge « candidat au
  ghosting ».

## Fichiers impactés (amendement)

| Fichier | Modification |
|---|---|
| `src/kpi/bdd/connexion.py` | Colonnes fermeture + table `parametre` (idempotent) |
| `src/kpi/bdd/modeles.py` | `DossierRepository` (fermeture, état, inactivité, lister/groupes), `ParametreRepository` |
| `src/kpi/web/routes.py` | Route `/` = liste dossiers, `/dossier/{id}`, création composite, fermeture ghost, filtres avancés |
| `src/kpi/web/gabarits/base.html`, `dossiers.html` (nouveau), `dossier_detail.html` (nouveau), `saisie.html` (redécoupé) | Refonte des écrans |
| `outils/rattacher_dossiers.py` (nouveau) | Rattachement rétroactif idempotent |
| `tests/test_bdd.py`, `tests/test_web.py` | Fermeture/ghost/état, écrans, filtres avancés, rétro-rattachement |
| `documentation/technique/architecture.md`, `documentation/utilisateur/saisie-suivi.md` | Mise à jour au fil de l'implémentation |

## Compatibilité (amendement)

- Les KPI existants ne changent pas (les requêtes sur `suivi_activite`
  restent identiques ; `dossier_id` ignoré).
- L'import Excel et la saisie d'un événement hors dossier (chemin
  actuel conservé pour la modification) continuent de fonctionner.
- Les bases existantes reçoivent les colonnes de fermeture et la table
  `parametre` à l'ouverture, sans perte ; le rattachement rétroactif est
  automatique au démarrage de l'application web (rien à lancer).
