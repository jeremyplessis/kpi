# Design

## Context

Voir `proposal.md` pour la motivation. État actuel : le formulaire
d'événement (`saisie.html`, routes `page_saisie` / `enregistrer_evenement`
/ `page_modifier` / `modifier_evenement`) saisit la personne (nom,
téléphone, email) et la prestation (nom, détail). La personne et la
prestation sont déjà portées par le dossier (`dossier.personne_id`,
`dossier.prestation_id`). En pratique, l'écran n'est plus atteignable
que depuis l'écran d'un dossier (`/evenements/nouveau?dossier=N`) ;
aucun lien ne pointe vers la route sans dossier. Le schéma n'est pas
touché : `suivi_activite.personne_id` (NOT NULL) et
`suivi_activite.prestation_id` restent, alimentés par le dossier.

## Goals / Non-Goals

**Goals :**

- Le formulaire d'événement se réduit à la date et au parcours
  (actions, canaux, provenance, commentaire).
- La création d'un événement exige le contexte d'un dossier ; la
  personne et la prestation enregistrées viennent du dossier.
- La modification conserve la personne, la prestation et le
  rattachement stockés.

**Non-Goals :**

- Aucun changement de schéma ni de migration : les colonnes
  `personne_id`, `prestation_id`, `dossier_id` de `suivi_activite`
  restent en l'état.
- Aucun changement des règles automatiques d'ouverture / rattachement
  dans `SuiviRepository` (elles restent la règle de l'import initial et
  de l'outil de rattachement rétroactif).
- Aucun changement des formulaires de dossier (« + Dossier »,
  modification de dossier), qui restent les seuls endroits de saisie de
  la personne et de la prestation.
- Les événements orphelins existants (dossier NULL) restent modifiables
  et supprimables ; seul leur *création* disparaît.

## Decisions

### D1 — Les clés internes `personne` / `prestation` restent, hors POST

`CHAMPS_FORMULAIRE` ne contient plus `personne`, `telephone`, `email`,
`prestation`, `detail_prestation` : ces clés ne sont jamais lues dans le
corps du POST. En revanche, le dictionnaire interne `_valeurs` conserve
les clés `personne`, `prestation`, `detail_prestation` : elles sont
alimentées côté serveur (dossier à l'ajout, événement stocké à la
modification) et traversent `_construire_evenement` comme avant.
*Alternative rejetée* : toucher au modèle `EvenementSuivi` ou au
`SuiviRepository` — le repository reçoit un événement complet et n'a
pas à savoir d'où viennent ses champs ; le schéma et l'import restent
ainsi hors de périmètre.

### D2 — Ajout : contexte de dossier obligatoire

- `page_saisie` (`GET /evenements/nouveau`) : paramètre `dossier` absent
  ou vide → redirection vers `/` (l'écran n'existe plus sans dossier) ;
  identifiant inconnu → 404 (comportement existant de
  `_dossier_ou_404`).
- `enregistrer_evenement` (`POST /evenements`) : champ `dossier` absent
  ou inconnu → aucun enregistrement, redirection vers `/`. Le dossier
  est rechargé depuis la base (jamais confiance au champ caché seul).
- La personne de l'événement = `dossier.personne_id` (relecture du nom
  via `PersonneRepository`) ; la prestation = le couple
  (nom, détail) du dossier, transmis à `_construire_evenement`.
- Le préremplissage contextuel (canal, provenance, canal2 depuis le
  dernier événement de la personne) est conservé ; le préremplissage de
  prestation / détail disparaît avec les champs.

### D3 — Modification : valeurs stockées prévalent

`modifier_evenement` charge l'événement avant la validation (comme il
le fait déjà pour `dossier`) et replacer `personne`, `prestation`,
`detail_prestation` depuis l'événement stocké dans `_valeurs`. Le POST
ne peut donc pas modifier l'identité. `_valeurs_depuis_evenement` et le
gabarit n'affichent plus ces valeurs, mais le dictionnaire continue de
les porter jusqu'à `_construire_evenement` (D1).

### D4 — Nettoyage de la logique morte de la route événement

- `_verifier_saisie` : plus de contrôle « personne obligatoire » (la
  date reste seule obligatoire).
- Détection de doublon de nom et message « Personne existante
  réutilisée » supprimés de `enregistrer_evenement` (aucune saisie de
  nom).
- `_verifier_coordonnees` et la gestion de `TelephoneUtiliseError`
  supprimés des deux routes d'événement (aucune saisie de téléphone) ;
  la méthode reste pour « + Dossier ».
- `_contexte_formulaire` n'embarque plus la datalist des personnes pour
  cet écran ; les référentiels prestation / détail ne sont plus
  nécessaires au gabarit d'événement (ils le restent pour les
  formulaires de dossier).

### D5 — Gabarit `saisie.html`

- Suppression des champs Personne / Téléphone / Email (le bloc « Qui et
  quand » devient un bloc « Quand » réduit à la date) et des champs
  Prestation / Détail (le bloc « La demande » garde l'action, le canal,
  la provenance et le champ caché `dossier`).
- Le script « Tout effacer » est inchangé fonctionnellement (il ne
  vidait déjà que les six champs du parcours) ; ses commentaires sont
  mis à jour (la liste des champs « qui ne bougent pas » perd
  personne / téléphone / email / prestation / détail).
- Le titre du formulaire, le bouton d'envoi et les retours contextuels
  (« Fermer », 105/106) sont inchangés.

## Risks / Trade-offs

- [Des événements orphelins restent dans les bases existantes] → ils
  restent modifiables / supprimables avec leur personne stockée ;
  l'outil `outils/rattacher_dossiers.py` reste la voie de rattachement.
- [Un POST forgé sans champ `dossier`] → refusé sans enregistrement
  (D2) ; l'événement ne peut plus être créé « hors dossier » depuis le
  web.
- [La prestation du dossier peut être absente] → l'événement est
  enregistré sans prestation (`prestation_id` NULL), comme aujourd'hui
  avec un champ laissé vide.
- [Rétrécissement de l'écran] → le formulaire garde ses deux bloces
  restants et sa mise en page en pleine largeur (90) ; aucune règle de
  charte n'est impactée au-delà de la disparition de champs.

## Migration Plan

Aucune migration de données : déploiement = mise à jour du code. Les
événements existants (avec ou sans dossier) sont lus et affichés comme
avant. Retour arrière = version précédente du code ; aucune donnée
écrite par la nouvelle version n'est incompatible.
