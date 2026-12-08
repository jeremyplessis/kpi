# Proposal

## Why

L'écran de saisie / modification d'un événement affiche aujourd'hui la
personne (nom, téléphone, email) et la prestation (nom, détail) alors
que ces informations sont portées par le **dossier** auquel l'événement
est rattaché (`dossier.personne_id`, `dossier.prestation_id`). Leur
présence dans le formulaire d'événement est redondante, source de
confusion (on peut y « changer » une personne ou une prestation qui ne
doivent pas bouger) et contredit le principe posé par les demandes
précédentes (98, 105) : l'événement ne porte que le parcours, le dossier
porte l'identité.

## What Changes

- Le formulaire d'événement (ajout, modification, ré-affichage après
  erreur) ne comporte plus les champs **Personne**, **Téléphone**,
  **Email**, **Prestation** et **Détail** : le bloc « Qui et quand » se
  réduit à la date.
- **BREAKING** : la création d'un événement exige le contexte d'un
  dossier (`/evenements/nouveau?dossier=N`). Sans paramètre de dossier
  (ou dossier inconnu), la page n'est plus accessible : retour à la
  liste des dossiers. Le POST `/evenements` sans dossier est refusé de
  la même façon.
- À l'enregistrement, la personne de l'événement est celle du dossier
  (jamais saisie, jamais modifiée) ; la prestation enregistrée sur la
  ligne `suivi_activite` est reprise du dossier (cohérence de la
  dénormalisation, aucun changement de schéma).
- À la modification, la personne et le rattachement au dossier restent
  ceux stockés ; la prestation stockée est conservée telle quelle.
- Le préremplissage contextuel depuis le dernier événement de la
  personne est conservé pour canal / provenance / canal de réponse,
  mais n'alimente plus la prestation ni le détail (champs disparus).
- L'écran n'indique plus « personne existante réutilisée » ni ne crée
  de personne : l'anti-doublon de nom et la saisie de coordonnées
  relèvent uniquement des formulaires de dossier (« + Dossier » et
  modification de dossier).
- « Tout effacer » garde son périmètre (les six champs du parcours) ;
  la liste des champs « qui ne bougent pas » perd les champs retirés.

## Capabilities

### New Capabilities

- aucune

### Modified Capabilities

- `saisie-suivi` : le formulaire d'événement se réduit à la date et au
  parcours (retrait de personne, téléphone, email, prestation, détail) ;
  l'ajout exige le contexte d'un dossier ; l'anti-doublon de personne et
  le préremplissage de prestation disparaissent de cet écran ; le
  périmètre de « Tout effacer » est recentré.
- `contacts-dossiers` : les règles automatiques d'ouverture et de
  rattachement d'un événement « sans dossier précisé » ne s'appliquent
  plus au formulaire web (toujours en contexte de dossier) ; elles
  restent la règle de l'import initial et du rattachement rétroactif
  des événements orphelins.

## Impact

- `src/kpi/web/routes.py` : `page_saisie`, `enregistrer_evenement`,
  `page_modifier`, `modifier_evenement`, `CHAMPS_FORMULAIRE`,
  `_valeurs_formulaire_vierges`, `_contexte_formulaire`,
  `_verifier_saisie`, `_verifier_coordonnees`, `_construire_evenement`,
  `_valeurs_depuis_evenement`, « Tout effacer ».
- `src/kpi/web/gabarits/saisie.html` : retrait des champs, du script
  « Tout effacer » et de la datalist des personnes.
- `src/kpi/bdd/modeles.py` (`SuiviRepository`) : reprise de la
  prestation du dossier à l'ajout ; pas de changement de schéma.
- `src/kpi/suivi.py` : `EvenementSuivi` inchangé en base (les colonnes
  `personne_id` et `prestation_id` restent, alimentées par le dossier).
- Tests : `tests/test_web.py`, `tests/test_kpi_web.py` (scénarios de
  saisie d'événement), `tests/test_bdd.py` si le comportement du
  repository évolue.
- Documentation : `documentation/utilisateur/saisie-suivi.md`,
  `documentation/technique/` (écran de saisie).
