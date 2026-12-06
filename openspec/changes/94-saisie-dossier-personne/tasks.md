# Tasks: Remontée automatique des informations de la personne dans « + Dossier »

## 1. Données des personnes dans le contexte du formulaire

- [ ] 1.1 Ajouter au contexte de `page_nouveau_dossier` et
  `_reafficher_nouveau_dossier` (pas dans `_contexte_formulaire`
  partagé) une liste `personnes_connues` d'objets portant
  `nom`, `cle` (nom normalisé via `PersonneRepository.normaliser_nom`),
  `telephone`, `email` et `statut` (via `DossierRepository.statut_derive`)
  pour les personnes actives — verify : lecture du contexte rendu,
  seuls les écrans « + Dossier » embarquent ces données

## 2. Remontée automatique dans le gabarit

- [ ] 2.1 Dans `nouveau_dossier.html`, sérialiser la liste en JSON
  dans une balise `<script type="application/json">` et ajouter le
  script inline d'écoute du champ `#personne` (événement `input`) :
  normalisation identique à `normaliser_nom` (NFKD sans accents,
  minuscules, sans espaces), remplissage de `#telephone`, `#email` et
  `#statut_contact` sur correspondance, vidage sur
  non-correspondance — verify : rendu de `/nouveau-dossier` avec une
  personne connue, le JSON et le script sont présents et cohérents
- [ ] 2.2 Mettre à jour les textes d'aide des champs téléphone,
  email et statut : les valeurs remontent pour une personne connue et
  sont prises en compte à l'enregistrement (remplacer « Enregistré
  uniquement si la personne est nouvelle ») — verify : lecture du
  gabarit rendu

## 3. Prise en compte des coordonnées à l'enregistrement

- [ ] 3.1 Étendre `_verifier_coordonnees` : pour une personne
  existante, refuser un téléphone porté par une **autre** personne
  (le téléphone de la personne visée reste valide) en passant par le
  repository — verify : test d'erreur avec le téléphone d'une autre
  personne, absence d'erreur avec le téléphone de la personne elle-même
- [ ] 3.2 Dans `creer_dossier`, pour une personne existante, mettre à
  jour les coordonnées via `definir_coordonnees` uniquement pour les
  champs non vides (champ vide = coordonnée inchangée) — verify :
  test de mise à jour du téléphone, test de champ vide laissant les
  coordonnées intactes
- [ ] 3.3 Conserver le comportement actuel pour une personne nouvelle
  (création avec coordonnées, unicité du téléphone) — verify : tests
  existants de création de dossier inchangés

## 4. Tests

- [ ] 4.1 `tests/test_web.py` : la page `/nouveau-dossier` embarque
  les données (clé normalisée, téléphone, email, statut dérivé) des
  personnes connues — verify :
  `.venv/bin/python -m unittest discover -s tests`
- [ ] 4.2 `tests/test_web.py` : mise à jour des coordonnées d'une
  personne existante à la création d'un dossier (téléphone et email
  non vides) — verify : idem
- [ ] 4.3 `tests/test_web.py` : champ vide laissant les coordonnées
  inchangées ; refus (statut 400) du téléphone d'une autre personne
  pour une personne existante — verify : idem
- [ ] 4.4 Vérifier la non-régression de l'ensemble des écrans et du
  calcul des indicateurs — verify :
  `.venv/bin/python -m unittest discover -s tests` complet
- [ ] 4.5 `.venv/bin/pycodestyle src/ tests/` — verify : aucune
  erreur PEP 8

## 5. Documentation

- [ ] 5.1 Mettre à jour `documentation/utilisateur/` (guide de saisie
  du suivi ou des dossiers) : remontée automatique des informations
  d'une personne connue, correction des coordonnées depuis
  « + Dossier » — verify : lecture du guide
- [ ] 5.2 Mettre à jour la documentation technique (schéma de la
  remontée : données embarquées, normalisation partagée, règles
  d'enregistrement) — verify : lecture de la documentation
