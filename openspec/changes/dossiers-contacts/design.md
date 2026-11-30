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
