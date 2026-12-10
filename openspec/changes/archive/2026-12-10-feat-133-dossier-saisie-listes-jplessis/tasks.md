# Tasks

## 1. Résolution des défauts côté serveur

- [x] 1.1 Ajouter la méthode d'aide `_defauts_obligatoires` dans
  `src/kpi/web/routes.py` (résolution par identité via
  `obligatoires.roles_obligatoires` et le nom courant lu depuis la
  base, exception
  « Demande » par nom actif) et vérifier par un test unitaire que le
  renommage d'une valeur obligatoire est suivi (nom courant retourné)
- [x] 1.2 Brancher les défauts dans `_valeurs_nouveau_dossier` et
  `_valeurs_formulaire_vierges` et vérifier par test que les valeurs
  par défaut attendues sont produites (prestation « non définie »,
  canaux « non défini », provenance et action photographe « non
  définie », action du contact « Demande », statut vide)
- [x] 1.3 Appliquer les défauts champ par champ dans
  `_valeurs_depuis_evenement` et `_valeurs_modification` uniquement
  quand la valeur stockée est vide, et vérifier par test que la valeur
  stockée prime (canal « Instagram » conservé, canal NULL → « non
  défini »)

## 2. Gabarits

- [x] 2.1 Paramétrer la macro `champ_select` des trois gabarits
  (`nouveau_dossier.html`, `modifier_dossier.html`, `saisie.html`) sur
  l'option vide et l'omettre pour les listes concernées, et vérifier
  par test web que « — » n'apparaît plus dans ces listes mais reste
  sur le Statut
- [x] 2.2 Poser l'attribut `data-defaut` sur les `select` concernés et
  adapter le script « Tout effacer » de `saisie.html` pour restaurer
  les défauts, et vérifier par test que le rendu porte les
  `data-defaut` corrects

## 3. Enregistrement

- [x] 3.1 Normaliser un POST vide des listes concernées vers la valeur
  obligatoire (défense en profondeur) dans la construction de
  l'événement et du dossier, et vérifier par test qu'un enregistrement
  sans toucher aux listes stocke explicitement « non défini(e) »
  (colonnes non NULL)
- [x] 3.2 Remplacer le repli `action_public or "Demande"` de
  `creer_dossier` par la valeur du formulaire et vérifier par test que
  « Demande » absent/inactif du référentiel laisse le champ sans
  défaut sans erreur

## 4. Normalisation KPI

- [x] 4.1 Remplacer l'étiquette « (vide) » des groupements par canal et
  canal de réponse par le nom courant de la valeur obligatoire
  (résolution par identité) dans `src/kpi/kpi/indicateurs.py`, et
  vérifier par test qu'un événement NULL et un événement « non
  défini » sont regroupés sous la même étiquette, y compris après
  renommage de la valeur obligatoire
- [x] 4.2 Mettre à jour les tests KPI existants qui figent « (vide) »
  (cas par cas, avec l'accord de l'utilisateurice si un réglage
  témoins change) et vérifier que la suite `test_calculs_kpi.py`
  passe

## 5. Tests transverses et documentation

- [x] 5.1 Compléter les suites `test_web.py` et `test_kpi_web.py` :
  défauts affichés sur les quatre écrans, ré-affichage après erreur,
  « Tout effacer », valeur stockée prime, et vérifier que toutes les
  suites du projet passent
- [x] 5.2 Mettre à jour la documentation utilisateur
  (`documentation/utilisateur/saisie-suivi.md` et guides dossier :
  valeurs par défaut, disparition de « — », « Tout effacer ») et la
  documentation technique concernée (écrans de saisie, valeurs
  obligatoires), et vérifier que les exemples documentés correspondent
  au comportement réel

## 6. Ajustements après le test manuel (2e itération)

- [x] 6.1 Préfixer les noms du catalogue des valeurs obligatoires
  (« prestation non définie », « action non définie », « canal non
  défini », « provenance non définie ») et migrer à l'ouverture les
  valeurs portant encore l'ancien nom (renommage libre respecté), et
  vérifier par tests `TestMigrationNomsObligatoires133`
- [x] 6.2 Fusionner le tiret « — » / « - » du référentiel action dans
  la valeur obligatoire (événements re-pointés, ligne supprimée,
  idempotent) et vérifier par le test `TestFusionTiretAction133`
- [x] 6.3 Présenter « prospect » par défaut sur le Statut de « +
  Dossier » (résolu par identité), y retirer « — », et vérifier par
  test que la création sans y toucher stocke « prospect » et que la
  modification de dossier avec statut vide ne touche pas au statut
- [x] 6.4 Neutraliser l'action obligatoire en absence d'action pour
  les KPI (règles demandes/réponses/ghosting inchangées sémantiquement)
  et vérifier par le test de normalisation étendu

## 7. Correction d'une prestation : fusion vers un couple existant

- [x] 7.1 Remplacer le refus « cible déjà prise » de la correction
  d'une prestation par une fusion (usages migrés, cible réactivée,
  source supprimée, prestation obligatoire protégée) et vérifier par
  les tests `test_correction_vers_cible_existante_fusionne`,
  `test_correction_detail_vide_vers_couple_retire_fusionne` et
  `test_fusion_de_la_prestation_obligatoire_refusee` (BDD et web)
