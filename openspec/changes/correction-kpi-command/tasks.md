# Tasks: Correction du lanceur KPI.command

## 1. Lanceur KPI.command

- [ ] 1.1 Détection d'uv (PATH, `~/.local/bin`, `~/.cargo/bin`) ; si absent,
  installation automatique via l'installateur officiel (`curl … | sh`),
  augmentation du PATH et re-localisation ; en cas d'échec, message avec la
  commande manuelle et arrêt propre — verify: tests uv absent (réussite et
  échec de l'installation)
- [ ] 1.2 Remplacer le bloc stamp + `pip install` et la création de venv par
  `uv sync` (toujours exécuté, hors bloc `KPI_SANS_MISE_A_JOUR`) — verify:
  tests premier lancement / lancements répétés
- [ ] 1.3 Repli : si `uv sync` échoue, avertir et lancer `.venv/bin/kpi`
  s'il existe, sinon message d'erreur clair — verify: tests repli
- [ ] 1.4 Conserver le bloc git inchangé (fetch borné, pull --ff-only,
  ré-exécution, garde-fou `_KPI_MAJ_REEXEC`) — verify: tests git existants
  passent toujours

## 2. Tests du lanceur

- [ ] 2.1 Adapter `tests/test_lanceur.py` : faux binaire `uv` journalisant
  ses appels (mode échec activable), suppression du faux `pip` — verify:
  `.venv` réel jamais touché
- [ ] 2.2 Nouveaux tests uv absent : (a) installation automatique simulée
  (faux `curl`, faux uv pré-posé dans un `$HOME` isolé) → `uv sync` et kpi
  lancés ; (b) `curl` en échec → message manuel, aucun lancement — verify:
  stdout + journal + code retour
- [ ] 2.3 Nouveau test : déplacement simulé du clone (chemin modifié) →
  `uv sync` exécuté, kpi lancé depuis le nouvel emplacement — verify: journal
- [ ] 2.4 Nouveau test : `uv sync` en échec → avertissement + lancement avec
  l'environnement existant — verify: stdout + journal
- [ ] 2.5 Adapter les tests git existants (pull, hors ligne, arbre sale,
  `KPI_SANS_MISE_A_JOUR`) au nouveau harnais — verify: tous passent

## 3. Documentation

- [ ] 3.1 `README.md` : mise en route avec uv (installation une fois,
  `uv sync`, `KPI.command`) — verify: commandes cohérentes avec le script
- [ ] 3.2 Créer `documentation/technique/lancement-application.md` (rôle du
  lanceur, uv, flux avec diagramme mermaid, garde-fous) et l'ajouter à la
  table des matières technique — verify: cohérence avec design.md
- [ ] 3.3 Vérifier `documentation/utilisateur/` : ajuster le paragraphe de
  lancement si le venv y est mentionné — verify: grep venv/pip

## 4. Spécification et vérifications globales

- [ ] 4.1 Créer la capability `openspec/specs/lancement-application/spec.md`
  (sync depuis le delta) — verify: cohérent
- [ ] 4.2 `.venv/bin/python -m unittest discover -s tests` — tous les tests
  passent, y compris `test_lanceur.py` complet
- [ ] 4.3 `.venv/bin/pycodestyle src/ tests/` — PEP 8 respecté
- [ ] 4.4 Test manuel réel : déplacer une copie du dossier du projet et
  lancer `KPI.command` depuis le nouvel emplacement — verify: l'application
  démarre sans reconstruction manuelle
