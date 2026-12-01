# Proposal: Hygiène de la saisie du suivi (D1)

## Why

L'analyse des 267 événements de la base montre que la saisie souffre de trois défauts qui dégradent la qualité des données et donc des KPI :

1. **Le référentiel `action` se pollue** : la saisie web crée automatiquement n'importe quelle valeur tapée (`obtenir_ou_creer`), d'où des entrées one-shot comme « rdv programmé 20/02 » ou « Ghost » qui n'ont de sens que pour une seule ligne et faussent les statistiques par action.
2. **Les champs contextuels sont majoritairement vides** : provenance 78 % vide, statut 60 %, prestation 60 %, canal 45 %. Quand on enchaîne plusieurs lignes pour la même personne, tout est à ressaisir à la main.
3. **Les personnes peuvent être créées en double** : aucune normalisation du nom à la saisie (« Justine Têtu » vs « justine tetu » créeraient deux personnes), et deux contacts n'ont qu'un numéro de téléphone comme nom.

De plus, les colonnes filtrées par les indicateurs (`action_public_id`, `action_photographe_id`, `statut_contact_id`, `prestation_id`, `canal_id`) ne sont pas indexées : chaque calcul de KPI scanne toute la table.

## What Changes

- **Nouveau** : liste fermée pour le référentiel `action` côté saisie web — une valeur d'action inconnue est refusée (formulaire réaffiché avec message) au lieu d'être créée à la volée. L'import Excel conserve la création automatique.
- **Nouveau** : nettoyage du référentiel `action` existant — les valeurs one-shot (« rdv programmé 20/02 », « Ghost ») sont retirées des listes (`actif = 0`) ; les événements qui les utilisent restent inchangés et continuent de s'afficher.
- **Nouveau** : mémorisation des dernières valeurs à la saisie — quand on enchaîne une nouvelle ligne pour une personne existante, le formulaire est pré-rempli avec le statut, la prestation, le détail, le canal et la provenance de son dernier événement.
- **Nouveau** : détection de doublons personne à la saisie — comparaison sur le nom normalisé (minuscules, sans accents, sans espaces) ; si un nom saisi correspond à une personne existante, c'est elle qui est réutilisée (avec un message informatif), aucune personne en double n'est créée.
- **Nouveau** : index SQLite sur les colonnes de filtre de `suivi_activite` (`statut_contact_id`, `prestation_id`, `detail_prestation_id`, `canal_id`, `canal2_id`, `provenance_id`, `action_public_id`, `action_photographe_id`).
- **Modifié** : `openspec/changes/hygiene-saisie-suivi/specs/saisie-suivi.md` — spécification delta de la capability `saisie-suivi`.
- **Modifié** : `tests/test_web.py`, `tests/test_bdd.py` — tests des nouveaux comportements.

### Hors périmètre

- Pas de modification du schéma des tables (seuls des index sont ajoutés).
- Pas de champs téléphone/email sur `personne` (voir le change `dossiers-contacts`, D2).
- Pas de table `dossier` (voir D2).
- Pas de changement des règles de calcul des KPI.
- Les valeurs one-shot retirées ne sont pas réassignées automatiquement vers d'autres actions : les événements concernés gardent leur valeur historique.
