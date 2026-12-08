# Tasks

## 1. Routes — ajout d'un événement

- [ ] 1.1 Retirer `personne`, `telephone`, `email`, `prestation` et
  `detail_prestation` de `CHAMPS_FORMULAIRE` ; ajuster
  `_valeurs_formulaire_vierges` et `_contexte_formulaire` (les clés
  internes `personne` / `prestation` / `detail_prestation` restent,
  alimentées côté serveur — design D1). Vérifier : plus aucun champ
  d'identité lu dans le POST (`grep` sur `_lire_formulaire` et
  `CHAMPS_FORMULAIRE`).
- [ ] 1.2 `page_saisie` : paramètre `dossier` absent ou vide →
  redirection vers `/` ; identifiant inconnu → 404 ; conserver le
  préremplissage canal / provenance / canal2 (plus de prestation).
  Vérifier : `GET /evenements/nouveau` sans dossier répond par une
  redirection vers `/`.
- [ ] 1.3 `enregistrer_evenement` : exiger un champ `dossier` valide
  (sinon redirection `/` sans enregistrement), charger le dossier,
  alimenter `_valeurs` avec sa personne et sa prestation (nom + détail)
  avant `_construire_evenement` ; supprimer la détection de doublon de
  nom, le message « Personne existante réutilisée »,
  `_verifier_coordonnees` et la gestion de `TelephoneUtiliseError` ;
  retirer le contrôle « personne obligatoire » de `_verifier_saisie`.
  Vérifier : un POST sans dossier n'écrit rien dans `suivi_activite`.
- [ ] 1.4 Ajouter / adapter les tests d'ajout dans `tests/test_web.py` :
  formulaire sans champ personne ni prestation, événement portant la
  personne et la prestation du dossier, POST sans dossier refusé,
  404 sur dossier inconnu. Vérifier :
  `.venv/bin/python -m unittest tests.test_web` passe.

## 2. Routes — modification d'un événement

- [ ] 2.1 `modifier_evenement` : recharger l'événement stocké avant la
  validation et replacer `personne`, `prestation`, `detail_prestation`
  (et `dossier`, déjà fait) dans `_valeurs` depuis les valeurs stockées
  (design D3) ; supprimer `_verifier_coordonnees` /
  `TelephoneUtiliseError` de cette route. Vérifier : un POST forgé
  tentant de changer `personne` laisse la personne stockée inchangée.
- [ ] 2.2 `_valeurs_depuis_evenement` : conserver les clés internes
  (elles traversent `_construire_evenement`) ; `page_modifier` n'a plus
  besoin de relire les coordonnées de la personne. Vérifier : la
  modification d'un événement conserve sa personne et sa prestation
  stockées.
- [ ] 2.3 Ajouter / adapter les tests de modification dans
  `tests/test_web.py` : personne et prestation inchangées après
  correction, événement orphelin (sans dossier) toujours modifiable.
  Vérifier : `.venv/bin/python -m unittest tests.test_web` passe.

## 3. Gabarit `saisie.html`

- [ ] 3.1 Retirer du gabarit les champs Personne (avec la datalist),
  Téléphone, Email, Prestation et Détail ; le bloc « Qui et quand »
  devient « Quand » avec la seule date ; le bloc « La demande » garde
  action / canal / provenance + champ caché `dossier`. Mettre à jour les
  commentaires du script « Tout effacer » (périmètre inchangé). Vérifier
  : les tests de rendu du formulaire (présence de la date, absence des
  champs retirés) passent.
- [ ] 3.2 Vérifier l'accessibilité du formulaire réduit (labels,
  `fieldset` / `legend` cohérents) et l'absence de référence morte aux
  champs retirés (`grep personne\\|prestation saisie.html`). Vérifier :
  plus aucune occurrence de champ retiré dans le gabarit.

## 4. Documentation et validation d'ensemble

- [ ] 4.1 Mettre à jour `documentation/utilisateur/saisie-suivi.md` :
  l'écran d'événement se réduit à la date et au parcours, la création
  exige un dossier ; illustrer avec un exemple. Vérifier : le guide
  décrit l'écran tel qu'il s'affiche.
- [ ] 4.2 Mettre à jour la documentation technique (écran de saisie,
  flux événement ← dossier) dans `documentation/technique/` avec un
  schéma mermaid si pertinent. Vérifier : cohérence avec le design D1-D5.
- [ ] 4.3 Lancer la suite complète et le style :
  `.venv/bin/python -m unittest discover -s tests` puis
  `.venv/bin/pycodestyle src/ tests/`. Vérifier : tout passe.

## Workflow follow-up

- Commit de la spécification (étape 4 du workflow traiter-demande), puis
  commit d'implémentation, test manuel par l'utilisateurice.
- Archivage du change (openspec-archive-change) et mise à jour du
  CHANGELOG après validation.
