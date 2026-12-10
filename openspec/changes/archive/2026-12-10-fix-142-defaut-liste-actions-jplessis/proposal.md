# Proposal

## Why

Le référentiel `action` mélange aujourd'hui dans une seule liste les
actions du contact et celles de la photographe, alors que les deux
colonnes du suivi ont des vocabulaires distincts : le contact demande,
la photographe répond. La valeur obligatoire « action non définie »
sert de valeur par défaut aux deux listes et dénote l'absence d'action
au lieu du geste le plus courant ; l'absence d'une valeur « Réponse »
empêche de consigner simplement la réponse de la photographe.

## What Changes

- Le référentiel `action` est **séparé en deux listes** :
  - « Actions du contact » (table `action_contact`, colonne
    « Action du contact » du suivi) avec la valeur obligatoire
    **« Demande »**, non supprimable, sélectionnée par défaut ;
  - « Actions de la photographe » (table `action_photographe`,
    colonne « Action de la photographe » du suivi) avec la valeur
    obligatoire **« Réponse »**, non supprimable, sélectionnée par
    défaut.
- Le renommage libre et la protection contre le retrait des valeurs
  obligatoires (117) s'appliquent aux deux nouvelles valeurs.
- **Migration à l'ouverture** d'une base existante :
  - la valeur obligatoire d'action portant encore « non définie » ou
    « action non définie » est renommée « Demande » ; un doublon
    « Demande » ordinaire est fusionné dans la valeur obligatoire ;
    le tiret historique (« - » / « — ») est fusionné dans la valeur
    obligatoire (passes existantes 133, inchangées sur le principe) ;
  - **éclatement** : chaque ligne de `action` est copiée dans
    `action_contact` si des événements l'utilisent en colonne
    contact, dans `action_photographe` si des événements l'utilisent
    en colonne photographe, et **dans les deux listes** si aucun
    événement ne l'utilise ; les événements sont re-pointés vers la
    copie de leur colonne ;
  - cas particulier de la valeur obligatoire renommée : ses
    références en colonne contact suivent « Demande » de la liste
    contact (identité migrée) ; ses références en colonne
    photographe sont re-pointées vers « Réponse » de la liste
    photographe ;
  - un « Réponse » ordinaire utilisé en colonne photographe est
    fusionné dans la valeur obligatoire « Réponse » (pas de doublon
    dans la liste photographe) ; utilisé en colonne contact, il
    devient une valeur ordinaire de la liste contact.
- La règle du défaut unique (133) s'applique **uniformément** : plus
  d'exception pour les actions, l'option vide « — » disparaît des
  deux listes et une soumission vide retombe sur la valeur
  obligatoire.
- **Conséquences KPI assumées** : les événements historiques portant
  l'ancienne valeur obligatoire en colonne contact comptent comme des
  demandes ; la valeur « Réponse » en colonne contact compte comme une
  réponse du contact ; l'action photographe « Réponse » n'affecte
  aucun indicateur.

## Capabilities

### New Capabilities

*(aucune)*

### Modified Capabilities

- `valeurs-obligatoires` : catalogue à deux référentiels d'action
  (« Demande » / « Réponse »), défaut unique sans exception d'action,
  migration (renommage, doublon, tiret, éclatement en deux listes),
  traitement des valeurs d'action dans les indicateurs.
- `saisie-suivi` : les listes « Action du contact » et « Action de la
  photographe » relèvent de deux référentiels distincts (saisie
  saisissable, valeurs one-shot) ; défauts de pré-remplissage
  (« Demande » / « Réponse »).
- `contacts-dossiers` : défauts du formulaire « + Dossier »
  (« Demande » pour l'action du contact, « Réponse » pour l'action
  de la photographe).
- `gestion-listes` : la page « Listes » présente deux sections
  « Actions du contact » et « Actions de la photographe » ; retrait
  et protection évalués par référentiel.

## Impact

- `src/kpi/bdd/connexion.py` : schéma — tables `action_contact` et
  `action_photographe` remplaçant `action`, clés étrangères et index
  de `suivi_activite`, migration d'éclatement à l'ouverture.
- `src/kpi/bdd/obligatoires.py` : catalogue (rôles `action_demande`,
  `action_reponse`), anciens noms, fusion du doublon, éclatement.
- `src/kpi/bdd/modeles.py` : `TABLES_REFERENTIELLES`,
  `COLONNES_UTILISATION`, requêtes (jointures vers les deux tables),
  garde-fous de retrait.
- `src/kpi/web/routes.py` et gabarits : défauts de formulaire, page
  `/listes` en deux sections d'actions.
- `outils/import_initial.py` : création des valeurs dans le
  référentiel correspondant à chaque colonne du classeur.
- `src/kpi/kpi/indicateurs.py` : inchangé (résolution par nom) ; effet
  mécanique du re-pointage sur les demandes historiques.
- Tests (`tests/test_bdd.py`, `tests/test_web.py`,
  `tests/test_calculs_kpi.py`, `tests/test_import_excel.py`) et
  documentation utilisateur et technique à mettre à jour.
