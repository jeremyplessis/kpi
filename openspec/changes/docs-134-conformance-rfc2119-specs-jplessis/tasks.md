# Tasks

## 1. Comptes de référence

- [ ] 1.1 Relever par spec la liste des requirements et de leurs
  scénarios avant retravail (snapshot `openspec show --json` par
  spec), pour vérifier à la fin qu'aucun scénario n'a été perdu

## 2. Conformité spec par spec

- [ ] 2.1 Mettre `lancement-application` en conformité : étapes
  WHEN/THEN des 5 scénarios de « Mise à jour du code depuis le dépôt
  distant », mots-clés MUST, descriptions raccourcies, et vérifier
  `openspec validate lancement-application --type spec --strict`
- [ ] 2.2 Mettre `lanceur` en conformité et vérifier en strict
- [ ] 2.3 Mettre `filtres-kpi` et `consultation-kpi` en conformité
  (25 avertissements) et vérifier en strict
- [ ] 2.4 Mettre `saisie-suivi` en conformité (20 avertissements) et
  vérifier en strict
- [ ] 2.5 Mettre `contacts-dossiers` en conformité (42
  avertissements) et vérifier en strict
- [ ] 2.6 Mettre `charte-graphique`, `taux-conversion`,
  `ordre-saisie`, `valeurs-obligatoires` et `gestion-listes` en
  conformité et vérifier en strict

## 3. Contrôles transverses

- [ ] 3.1 Vérifier que `openspec validate --specs --strict` passe à
  15/15 et que `openspec validate --specs` reste sans erreur
- [ ] 3.2 Vérifier par spec qu'aucun scénario n'a été perdu ni
  renommé par rapport au snapshot de la tâche 1.1, et que la suite
  des tests du projet passe (aucun fichier de code touché)
