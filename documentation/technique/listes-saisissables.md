# ✍️ Listes saisissables des formulaires

Depuis la demande 138, toutes les listes des formulaires de saisie se
comportent comme le champ « Personne - Nom » : elles proposent les
valeurs connues **et acceptent la saisie directe d'une valeur
absente**, sans passer par la page « Listes ».

Listes concernées :

| Formulaire | Listes saisissables |
|---|---|
| « + Dossier » | Prestation, Action du contact, Canal du contact, Provenance, Action de la photographe, Canal de réponse |
| Modification d'un dossier | Prestation |
| Événement (ajout, modification, ré-affichage après erreur) | Action du contact, Canal du contact, Provenance, Action de la photographe, Canal de réponse |

Le **Statut** reste une liste déroulante fermée : sur la modification
d'un dossier, le vide y signifie « ne pas toucher au statut ».

## 🧩 Motif d'interface : `input` + `datalist`

Chaque liste est un `<input type="text" list="…">` accompagné d'un
`<datalist>` alimenté par les valeurs **actives** du référentiel
(motif déjà utilisé par « Personne - Nom »). Le navigateur filtre
les suggestions pendant la frappe ; une valeur absente se tape
librement.

Le gabarit `saisie.html` porte la macro `champ_saisissable` qui
rend ce couple. La valeur par défaut (133) est portée par
l'attribut `data-defaut`, réutilisé par le script « Tout effacer ».

## 🧭 Résolution à l'enregistrement

La résolution d'une valeur saisie est centralisée dans
`ReferentielRepository` (`src/kpi/bdd/modeles.py`) :

- `obtenir_ou_creer_saisie(_table, _valeur)` — référentiels simples ;
- `obtenir_ou_creer_couple_saisie(_nom, _detail)` — couples de
  prestation (le libellé saisi « Nom — Détail » est d'abord
  décomposé par `analyser_libelle_couple`, 125).

```mermaid
flowchart TD
    A["✍️ Valeur saisie dans une liste<br/>(canal, actions du contact ou de la photographe, provenance…)"] --> B{"Clé normalisée<br/>(casse, accents, espaces)<br/>d'une valeur existante ?"}
    B -- "oui, active" --> C["♻️ Réutilise l'identifiant<br/>(orthographe enregistrée)"]
    B -- "oui, retirée (actif = 0)" --> D["🔄 Réactive (actif = 1)<br/>puis réutilise"]
    B -- "non" --> E["➕ Crée la valeur (active)"]
    C --> F["💾 Événement / dossier enregistré"]
    D --> F
    E --> F
    A -- "vide (POST forgé)" --> G["🔒 Valeur obligatoire par défaut (133)"]
    G --> F
```

Trois règles à retenir :

1. **Rapprochement normalisé** — la clé ignore la casse, les accents
   et les espaces (`normaliser_cle`, fonction partagée avec la
   normalisation des noms de personnes) : « INSTAGRAM » réutilise
   « instagram » déjà enregistré, sans créer de quasi-doublon.
2. **Réactivation** — une valeur retirée depuis la page « Listes »
   qui est resaisie est réactivée (même sémantique que le ré-ajout
   manuel), jamais dupliquée.
3. **Création** — une valeur inconnue est créée active et apparaît
   immédiatement dans la page « Listes » et dans les suggestions.

Les prestations suivent la même résolution **par couple** : le
rapprochement porte sur le (nom, détail) décomposé.

## 🔌 Points de branchement

- `SuiviRepository._id_referentiel` et `_id_prestation`
  (`src/kpi/bdd/modeles.py`) : tout événement enregistré ou corrigé
  passe par la résolution saisie. `SuiviRepository` étant partagé
  avec l'import du classeur (`outils/import_initial.py`), l'import
  hérite du rapprochement normalisé — la création automatique des
  valeurs inconnues, son comportement historique, est conservée.
- `creer_dossier` et `modifier_dossier` (`src/kpi/web/routes.py`) :
  la prestation du dossier passe par
  `obtenir_ou_creer_couple_saisie`.
- L'ancienne validation « liste fermée » des actions
  (`_verifier_actions_actives`) a été **supprimée** : plus aucune
  valeur de liste n'est refusée à la saisie web. Depuis la
  séparation des actions en deux référentiels (142), chaque colonne
  du suivi résout ses valeurs dans sa propre liste :
  « Action du contact » dans `action_contact`, « Action de la
  photographe » dans `action_photographe` — une même valeur (ex.
  « Devis ») peut exister dans les deux listes, retirée de l'une
  et active dans l'autre.

## ✅ Tests associés

- `tests/test_bdd.py` — `TestObtenirOuCreerSaisie`,
  `TestCoupleSaisiePrestation` : rapprochement normalisé,
  réactivation, création, refus de `prestation` en référentiel
  simple.
- `tests/test_web.py` — `TestListesSaisissables` : rendu
  `input` + `datalist`, suggestions sans les valeurs retirées,
  création d'un canal saisi, réutilisation d'orthographe, prestation
  saisie sur « + Dossier » et sur la modification, ré-affichage
  après erreur.
