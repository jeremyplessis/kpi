# Tasks

## 1. Code couleur du statut « en cours »

- [x] 1.1 Dans `src/kpi/web/gabarits/base.html`, remplacer les
       couleurs de `a.carte-dossier.carte-en-cours` : liseré
       `#ABA857` → `#ABB59D`, fond `#E8E6D0` → `#D0D3C5`, avec les
       commentaires citant les nuances du vert (famille 04). Vérifier
       en rechargeant la liste des dossiers que les cartes en cours
       sont en vert et l'étiquette « client » toujours en vert clair.
- [x] 1.2 Dans le même fichier, remplacer le liseré de
       `.entete-dossier.carte-en-cours` : `#ABA857` → `#ABB59D`.
       Vérifier sur l'écran d'un dossier en cours que le liseré de
       l'en-tête est cohérent avec la carte de la liste.

## 2. Tests

- [x] 2.1 Lancer la suite des tests web (`.venv/bin/python -m
       unittest tests.test_web`) et vérifier qu'elle passe sans
       modification : les tests vérifient les classes CSS, pas les
       valeurs hexadécimales du statut « en cours ». Si un témoin
       hexadécimal échoue, l'ajuster au cas par cas avec
       l'utilisatrice.

## 3. Documentation

- [x] 3.1 Mettre à jour la ligne « en cours » du tableau du code
       couleur dans `documentation/technique/architecture.md`
       (~ligne 399 : `#ABA857 / #E8E6D0 (vert clair)` →
       `#ABB59D / #D0D3C5 (vert)`). Vérifier que la table ne mentionne
       plus d'anciens codes pour ce statut.
- [x] 3.2 Mettre à jour `documentation/utilisateur/saisie-suivi.md`
       si le guide décrit la couleur des dossiers en cours ou la
       distinction avec l'étiquette « client » ; vérifier en relisant
       la section code couleur du guide.

## Workflow follow-up

- Étapes 4 à 12 de la skill traiter-demande (commit docs, tests
  complets, commit implémentation, archivage, CHANGELOG, push, MR,
  suppression de branche) — hors du périmètre de ces tâches.
