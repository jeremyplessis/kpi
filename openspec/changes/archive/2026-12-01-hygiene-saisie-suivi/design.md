# Design: Hygiène de la saisie du suivi (D1)

## Vue d'ensemble

Quatre mécanismes, tous dans la couche web + repository, sans toucher à la structure des tables (hors index) :

1. Liste fermée pour `action` à la saisie web.
2. Pré-remplissage du formulaire depuis le dernier événement de la personne.
3. Normalisation du nom de personne pour éviter les doublons.
4. Index sur les colonnes de filtre de `suivi_activite`.

## Décisions techniques

### 1. Liste fermée pour `action` (S2)

Aujourd'hui, `SuiviRepository.ajouter()` passe chaque champ par `_id_referentiel()` → `ReferentielRepository.obtenir_ou_creer()`, qui crée la valeur si elle n'existe pas. C'est utile pour l'import Excel (données historiques) mais nocif pour la saisie web.

**Décision** : ajouter un paramètre `creer_si_inconnu: bool = True` à `_id_referentiel()` (ou une méthode dédiée `identifier_ou_erreur`). Dans la route web `enregistrer_evenement` / `modifier_evenement`, les champs `action_public` et `action_photographe` passent par une validation : si la valeur n'est pas dans les valeurs actives du référentiel `action`, le formulaire est réaffiché avec un message d'erreur (« Action inconnue, choisissez dans la liste »). L'import (`outils/import_initial.py`) continue d'utiliser `obtenir_ou_creer`.

Les autres référentiels (canal, provenance, prestation…) restent en création automatique : ce sont des libellés libres par nature.

**Nettoyage des valeurs one-shot** : tâche manuelle via l'écran Listes (retirer « rdv programmé 20/02 » et « Ghost » → `actif = 0`), + une tâche dans `tasks.md` pour identifier toutes les valeurs de `action` utilisées par un seul événement et les retirer. Les événements existants continuent d'afficher l'ancienne valeur (la jointure porte sur l'id, pas sur `actif`).

### 2. Pré-remplissage du formulaire (S1)

`page_saisie` accepte déjà `?personne=...` (utilisé par `_rediriger_vers_saisie` après enregistrement). **Décision** : quand ce paramètre est présent, `page_saisie` interroge `SuiviRepository` pour le dernier événement de cette personne (max par date, ordre_saisie) et passe ses valeurs (`statut_contact`, `prestation`, `detail_prestation`, `canal`, `provenance`, `canal2`) comme valeurs par défaut dans le contexte du template `saisie.html`. La date reste « aujourd'hui », la personne reste pré-remplie, les actions et le commentaire restent vides.

Nouvelle méthode repository : `SuiviRepository.dernier_evenement_personne(personne_id) -> EvenementSuivi | None`.

### 3. Détection de doublons personne (S3)

**Décision** : ajouter à `PersonneRepository` :

- `normaliser_nom(nom: str) -> str` : minuscules, normalisation Unicode NFKD sans accents, espaces supprimés.
- `trouver_par_nom_normalise(nom: str) -> int | None` : `SELECT id FROM personne WHERE ...` — SQLite ne normalise pas Unicode nativement, donc la comparaison se fait en Python : charger les personnes actives, normaliser, comparer. La table `personne` fait ~108 lignes, un scan est acceptable.

Dans la route `enregistrer_evenement` : si `obtenir_ou_creer` allait créer la personne, appeler d'abord `trouver_par_nom_normalise` ; si trouvé, réutiliser cet id et passer un message informatif (« Personne existante réutilisée : <nom> ») dans l'URL de redirection (paramètre `message` déjà prévu par `_rediriger_vers_saisie` ? à vérifier, sinon l'ajouter).

### 4. Index (R1)

Ajouter dans `SCHEMA` (connexion.py), qui est exécuté avec `CREATE INDEX IF NOT EXISTS` à chaque ouverture (idempotent, migration gratuite) :

```sql
CREATE INDEX IF NOT EXISTS idx_suivi_statut ON suivi_activite(statut_contact_id);
CREATE INDEX IF NOT EXISTS idx_suivi_prestation ON suivi_activite(prestation_id);
CREATE INDEX IF NOT EXISTS idx_suivi_detail ON suivi_activite(detail_prestation_id);
CREATE INDEX IF NOT EXISTS idx_suivi_canal ON suivi_activite(canal_id);
CREATE INDEX IF NOT EXISTS idx_suivi_canal2 ON suivi_activite(canal2_id);
CREATE INDEX IF NOT EXISTS idx_suivi_provenance ON suivi_activite(provenance_id);
CREATE INDEX IF NOT EXISTS idx_suivi_action_public ON suivi_activite(action_public_id);
CREATE INDEX IF NOT EXISTS idx_suivi_action_photo ON suivi_activite(action_photographe_id);
```

## Fichiers impactés

| Fichier | Modification |
|---|---|
| `src/kpi/bdd/connexion.py` | 8 index ajoutés dans `SCHEMA` |
| `src/kpi/bdd/modeles.py` | `PersonneRepository.normaliser_nom`, `trouver_par_nom_normalise` ; `SuiviRepository.dernier_evenement_personne` ; validation liste fermée pour `action` |
| `src/kpi/web/routes.py` | `page_saisie` pré-remplit depuis le dernier événement ; `enregistrer_evenement`/`modifier_evenement` valident `action` et réutilisent la personne normalisée |
| `src/kpi/web/gabarits/saisie.html` | Affichage des valeurs par défaut + message d'erreur action inconnue |
| `tests/test_bdd.py`, `tests/test_web.py` | Tests des 4 mécanismes |
| `openspec/specs/saisie-suivi/spec.md` | Nouvelle capability (sync depuis le delta) |
