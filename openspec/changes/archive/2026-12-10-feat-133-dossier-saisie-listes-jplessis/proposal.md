# Proposal

## Why

Les listes déroulantes des formulaires de dossier et d'événement présentent
par défaut l'option vide « — », alors que les référentiels disposent déjà de
valeurs obligatoires « non défini(e) » qui expriment précisément l'absence de
renseignement. L'utilisatrice doit donc ouvrir chaque liste pour un choix qui
correspond au cas le plus courant, et l'enregistrement d'un « — » laisse des
colonnes NULL dont le sens (« absence ») est le même que celui de la valeur
obligatoire.

## What Changes

- Chaque liste déroulante des écrans de saisie / modification de dossier
  (« + Dossier », `/dossier/<id>/modifier`) et de saisie / modification
  d'événement (`/evenements`, `/evenements/<id>/modifier`, ré-affichages après
  erreur inclus) dont le référentiel possède une valeur obligatoire **unique**
  présente cette valeur sélectionnée par défaut à la place de « — » :
  - Prestation → « prestation non définie » (couple sans détail) ;
  - Canal du contact et Canal de réponse → « canal non défini » ;
  - Provenance → « provenance non définie » ;
  - Action de la photographe → « action non définie ».
- **Exception** : « Action du contact » a « Demande » pour valeur par défaut sur
  tous ces écrans (déjà le cas dans « + Dossier », étendu au formulaire
  d'événement).
- Le Statut du formulaire « + Dossier » présente « prospect » par défaut
  (résolu par identité) et perd son option « — » ; la modification d'un
  dossier la garde (le vide y signifie « ne pas toucher au statut »).
- Les valeurs obligatoires non statutaires sont renommées dans le
  catalogue (« prestation non définie », « action non définie »,
  « canal non défini », « provenance non définie ») ; à l'ouverture
  d'une base existante, les valeurs portant encore l'ancien nom sont
  migrées (renommage libre respecté) et le tiret « - » des actions
  est fusionné dans « action non définie ».
- L'option « — » disparaît des listes concernées (elle reste sur le Statut) ;
  à l'enregistrement, la valeur par défaut affichée est stockée explicitement
  dans la base (plus de NULL silencieux pour ces champs).
- « Tout effacer » sur le formulaire d'événement réaffiche les valeurs par
  défaut au lieu de champs vides (les listes concernées n'offrent plus de
  choix vide).
- Dans « Listes » / Prestations, corriger une prestation vers un couple
  déjà existant (y compris en vidant la zone « Détail ») **fusionne** :
  dossiers et événements migrent vers le couple cible, la cible retire est
  réactivée, la ligne source disparaît.
- Dans les tableaux de consultation des KPI, l'absence de canal (NULL)
  n'est plus étiquetée « (vide) » : elle est regroupée avec la valeur
  obligatoire, sous son nom courant ; une action portant la valeur
  obligatoire compte comme l'absence d'action (rôle du tiret
  historique « - »).
- En modification, les valeurs déjà stockées priment : la valeur obligatoire
  n'est présentée par défaut que si aucune valeur n'est stockée pour le champ.

## Capabilities

### New Capabilities

(aucune — le comportement s'ajoute aux capabilities existantes)

### Modified Capabilities

- `valeurs-obligatoires` : nouvelle exigence — toute valeur obligatoire unique
  d'un référentiel est la valeur par défaut des listes de saisie qui proposent
  ce référentiel, l'option vide « — » étant retirée de ces listes.
- `contacts-dossiers` : les défauts du bloc « Premier événement » du
  formulaire « + Dossier » changent (canal, provenance, action photographe et
  canal de réponse ne sont plus vides par défaut) ; la liste Prestation des
  formulaires « + Dossier » et de modification de dossier présente « non
  définie » par défaut quand aucune prestation n'est stockée.
- `gestion-listes` : la correction d'une prestation vers un couple
  existant fusionne (usages migrés, ligne source supprimée, cible
  réactivée) au lieu d'être refusée ; la zone « Détail » peut rester
  vide (détail « non défini »), y compris quand le couple sans détail
  existe déjà.
- `saisie-suivi` : le formulaire d'événement (ajout, modification,
  ré-affichage après erreur) présente les valeurs obligatoires par défaut
  (action du contact « Demande » comprise) ; le pré-remplissage depuis le
  dernier événement ne s'applique qu'aux champs sans valeur stockée ;
  « Tout effacer » réaffiche les valeurs par défaut au lieu de vider les
  champs.

## Impact

- `src/kpi/web/routes.py` : valeurs par défaut des formulaires
  (`_valeurs_nouveau_dossier`, `_valeurs_formulaire_vierges`,
  `_valeurs_depuis_evenement`, `_valeurs_modification`, ré-affichages) et
  conversion à l'enregistrement (la valeur obligatoire devient un choix
  ordinaire, plus de NULL pour les listes concernées).
- `src/kpi/web/gabarits/nouveau_dossier.html`, `modifier_dossier.html`,
  `saisie.html` : macro `champ_select` (retrait de l'option « — » pour les
  listes concernées) et script « Tout effacer ».
- `src/kpi/bdd/obligatoires.py` / `modeles.py` : résolution des valeurs
  obligatoires pour l'affichage (identité suivée, pas de comparaison de nom en
  dur).
- `src/kpi/suivi.py` : création d'événement avec les valeurs par défaut.
- `src/kpi/kpi/indicateurs.py` : regroupement de l'absence de canal sous la
  valeur obligatoire (fin de l'étiquette « (vide) » pour canal et canal de
  réponse).
- Tests : `tests/test_web.py`, `tests/test_kpi_web.py` (défauts affichés,
  enregistrement, « Tout effacer »), `tests/test_calculs_kpi.py`
  (regroupement des canaux).
- Documentation utilisateur (`documentation/utilisateur/saisie-suivi.md` et
  guides dossier) à mettre à jour.
