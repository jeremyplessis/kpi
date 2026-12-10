# Design

## Context

Les référentiels (`canal`, `provenance`, `statut_contact`, `prestation`,
`action`) sont éditables via la page `/listes` : le retrait d'une valeur
correspond à `actif = 0` (jamais de destruction, D75). Aucun référentiel n'est
amorcé à la création de la base : les listes démarrent vides. Enfin, les noms
« client » et « prospect » sont comparés en dur à plusieurs endroits :

- `src/kpi/kpi/indicateurs.py` : filtre `_evenement.statut_personne ==
  "prospect"` (NbProspects), statut par défaut « prospect » quand le statut
  stocké est vide (98) ;
- `src/kpi/bdd/modeles.py` : `_id_statut("client")` au passage client
  (crée le statut s'il manque — donc recréerait un doublon après renommage) ;
- `src/kpi/web/routes.py` : `classe_statut` (badges) et la logique cycle de
  vie prospects qui compare `_statut != "client"`.

Les événements exposent `statut_personne` (nom joint depuis
`statut_contact`) via `SuiviRepository.lister()`. Les indicateurs sont des
fonctions pures sur ces événements, sans accès à la base. La table
`parametre` (clé/valeur) existe déjà et est utilisée pour les seuils.

## Goals / Non-Goals

**Goals:**

- Garantir la présence et l'activité des valeurs obligatoires à chaque
  ouverture de base, sans migration de schéma.
- Interdire le retrait de ces valeurs aux deux niveaux existants (route web,
  garde-fou repository).
- Rendre les règles métier (« client », « prospect ») insensibles au
  renommage de ces valeurs.

**Non-Goals:**

- Interdire le renommage d'une valeur obligatoire (choix explicite de
  l'utilisatrice : seul le retrait est interdit).
- Protéger « Demande », « Réservation », « Réponse » etc. (règles d'action
  public) : hors périmètre de cette demande.
- Modifier la structure des tables de référence (aucune colonne ajoutée).

## Decisions

### D1 — Catalogue centralisé dans la couche `bdd`

Une constante unique `VALEURS_OBLIGATOIRES` dans un module dédié
`src/kpi/bdd/obligatoires.py` (tuple de `(table, rôle, nom, détail)`,
`détail` valant `None` sauf pour `prestation` où le couple est
(« non définie », sans détail)). Les rôles distinguent chaque valeur
(« statut_client », « statut_prospect », « action_non_definie »,
« canal_non_defini », « provenance_non_definie »,
« prestation_non_definie »).

*Pourquoi un module dédié plutôt que `modeles.py`* : `modeles.py`
importe déjà `connexion.py`, et l'amorçage (D3) a besoin du catalogue
depuis `connexion.py` — placer le catalogue dans `modeles.py` créerait
une dépendance circulaire. Le module `obligatoires.py` n'importe aucun
autre module du paquet : `connexion.py` (amorce) et `modeles.py`
(garde-fou, résolution) l'importent sans cycle.

*Alternative rejetée* : durcir les noms dans chaque module consommateur —
sources de désynchronisation multiples.

### D2 — Identité persistée dans la table `parametre`

Chaque valeur obligatoire est suivie par son identifiant de ligne :
clé `obligatoire.<table>.<rôle>` (ex. `obligatoire.statut_contact.client`)
→ valeur = identifiant en base. C'est ce lien qui survit au renommage :
le nom change, l'identifiant non.

*Alternatives rejetées* :
- colonne `obligatoire` sur les tables de référence : migration de schéma
  pour cinq tables, et n'identifie pas quel statut est « client » vs
  « prospect » ;
- recherche par nom à chaque usage : casse dès le premier renommage.

### D3 — Amorçage à l'ouverture de la base (connexion.py)

`BaseDonnees.__init__` appelle un amorçage après la création/migration du
schéma, dans la même transaction que l'ouverture. Pour chaque valeur du
catalogue :

1. lire l'identifiant dans `parametre` ; s'il est absent, chercher la ligne
   par son nom ;
2. si la ligne est introuvable, l'insérer ; si elle est inactive, la
   réactiver (`actif = 1`) ;
3. écrire l'identifiant dans `parametre` s'il n'y était pas.

L'amorçage n'écrit rien quand la base est déjà conforme. Il ne modifie pas
le schéma, donc ne déclenche pas la sauvegarde horodatée (110). Le code
d'amorçage vit dans `connexion.py` (la couche `bdd` exécute déjà le SQL de
schéma ; les repositories ne sont pas importés par `connexion.py`, et le
faire créerait une dépendance circulaire).

### D4 — Garde-fou retrait

Nouvelle exception `ValeurObligatoireError` dans `modeles.py`, levée par
`ReferentielRepository.retirer()` **avant** le comptage d'utilisation,
lorsque l'identifiant de la valeur visée (résolu par nom) correspond à une
valeur obligatoire suivie dans `parametre`. La route
`retirer_valeur_liste` capte ce cas et affiche un message dédié (« valeur
obligatoire pour le fonctionnement de l'application ») sans écriture. La
page `/listes` marque chaque valeur obligatoire pour désactiver son bouton
« Retirer » (et afficher un badge « obligatoire »).

La résolution nom → identifiant → `parametre` reste correcte après
renommage : `retirer` est toujours appelé avec le nom courant, dont
l'identifiant est celui suivi.

### D5 — Rôle canonique exposé par la lecture des événements

Pour que le moteur KPI et la logique de passage client cessent de comparer
des noms en dur sans changer la signature pure des indicateurs,
`SuiviRepository.lister()` calcule un **rôle canonique** par jointure :
`statut_obligatoire` vaut « client » ou « prospect » quand
`statut_contact_id` correspond à l'identifiant suivi dans `parametre`,
`None` sinon. Le champ est ajouté au dataclass `EvenementSuivi` (suivi.py).

- `indicateurs.py` : `statut_personne == "prospect"` devient
  `statut_obligatoire == "prospect"` ; le statut vide par défaut
  « prospect » (98) reste inchangé (statut non renseigné ≠ statut renommé) ;
  les regroupements d'affichage par statut continuent d'utiliser le nom
  réel (`statut_personne`).
- `modeles.py` : `_id_statut("client")` (passage client) est remplacé par la
  résolution de l'identifiant suivi ; à défaut de ligne suivie, la
  résolution échoue explicitement (l'amorçage garantit qu'elle existe).
- `routes.py` : `classe_statut` et la logique cycle de vie comparent le rôle
  canonique, pas le nom.

*Alternative rejetée* : passer les noms résolus en paramètre de
`calculer()` — change la signature de tous les indicateurs et du registre.

### D6 — Import initial

`outils/import_initial.py` importe les statuts du classeur par nom via
`obtenir_ou_creer` : sur une base amorcée, « client » et « prospect »
existent déjà et sont réutilisés. Si l'utilisatrice a renommé la valeur
obligatoire avant un réimport (`--force`), l'import créerait une nouvelle
ligne portant l'ancien nom : risque accepté et documenté (l'import initial
est une opération unique, hors renommage).

## Risks / Trade-offs

- [L'amorçage s'exécute à chaque ouverture de base] → Lecture à moindre
  coût (une requête par valeur obligatoire), écriture uniquement si
  nécessaire ; pas de sauvegarde horodatée déclenchée (aucune modification
  de schéma).
- [Renommage de « client » : les badges et documents continuent d'afficher
  le nom réel] → Comportement voulu : le renommage reste visible, seule la
  sémantique métier est portée par le rôle canonique.
- [Base ouverte par un ancien exécutable après renommage] → Sans le rôle
  canonique, l'ancien code recréerait « client » par nom au passage client ;
  le déploiement de la version est la migration (aucun schéma à migrer).
- [Suppression physique de la ligne suivi dans `parametre`] → Les lignes de
  référence n'étant jamais détruites (uniquement `actif = 0`), l'identifiant
  suivi reste valide ; l'amorçage répare toute incohérence au prochain
  démarrage.

## Migration Plan

Aucune migration de schéma : la table `parametre` existante stocke les
identités. Déployer la nouvelle version suffit : au premier démarrage,
l'amorçage crée/réactive les valeurs manquantes et enregistre les
identités. Retour arrière : redéployer la version précédente ; les lignes
créées sont des valeurs de liste ordinaires, sans effet sur l'ancien code.

## Open Questions

Aucune : les choix (renommage autorisé, résolution par identité, défaut
« prospect » inchangé pour statut vide) sont tranchés avec l'utilisatrice.
