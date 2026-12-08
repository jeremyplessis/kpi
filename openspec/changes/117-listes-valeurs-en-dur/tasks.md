# Tasks

## 1. Catalogue et amorçage des valeurs obligatoires

- [ ] 1.1 Définir `VALEURS_OBLIGATOIRES` dans `src/kpi/bdd/modeles.py`
      (table, rôle, nom, détail) pour les six valeurs, et vérifier par un
      test unitaire que le catalogue couvre exactement les cinq référentiels
      attendus (2 statuts, 1 couple prestation, 1 action, 1 canal,
      1 provenance)
- [ ] 1.2 Implémenter l'amorçage dans `BaseDonnees.__init__`
      (`src/kpi/bdd/connexion.py`) : résolution par `parametre`
      (`obligatoire.<table>.<rôle>`), recherche par nom, création,
      réactivation, enregistrement de l'identifiant ; vérifier par tests
      dans `tests/test_bdd.py` les scénarios base vierge, base existante
      incomplète, valeur inactive réactivée sans doublon, et base déjà
      conforme non réécrite

## 2. Protection contre le retrait

- [ ] 2.1 Ajouter `ValeurObligatoireError` et le garde-fou dans
      `ReferentielRepository.retirer()` (`src/kpi/bdd/modeles.py`),
      résolu par identifiant via `parametre` ; vérifier par tests dans
      `tests/test_bdd.py` : retrait d'une valeur obligatoire refusé même
      non utilisée, retrait d'une valeur ordinaire non utilisée toujours
      autorisé, refus après renommage de la valeur obligatoire
- [ ] 2.2 Refuser le retrait côté web dans `retirer_valeur_liste()`
      (`src/kpi/web/routes.py`) avec un message dédié (« valeur obligatoire
      pour le fonctionnement de l'application ») et marquer les valeurs
      obligatoires dans `page_listes()` ; vérifier par tests dans
      `tests/test_web.py` : message d'erreur affiché, base inchangée,
      retrait d'une valeur ordinaire inchangé

## 3. Résolution par identité (rôle canonique)

- [ ] 3.1 Ajouter `statut_obligatoire` au dataclass `EvenementSuivi`
      (`src/kpi/suivi.py`) et le calculer par jointure dans
      `SuiviRepository.lister()` (`src/kpi/bdd/modeles.py`) à partir des
      identités suivies ; vérifier par un test dans `tests/test_bdd.py`
      que le rôle canonique suit l'identifiant (et non le nom) après
      renommage des statuts
- [ ] 3.2 Remplacer les comparaisons en dur dans `indicateurs.py`
      (`statut_personne == "prospect"` → `statut_obligatoire ==
      "prospect"`), en laissant le défaut « prospect » pour statut vide
      (98) et les regroupements d'affichage sur le nom réel ; vérifier par
      des tests dans `tests/test_calculs_kpi.py` : comptages inchangés sur
      données nominales, comptages conservés après renommage du statut
      obligatoire
- [ ] 3.3 Remplacer `_id_statut("client")` au passage client
      (`PersonneRepository`, `src/kpi/bdd/modeles.py`) par la résolution de
      l'identifiant suivi avec erreur explicite s'il manque ; vérifier par
      un test dans `tests/test_bdd.py` que le passage client fonctionne
      après renommage du statut « client »
- [ ] 3.4 Adapter `classe_statut` et la logique cycle de vie prospects
      (`src/kpi/web/routes.py`) au rôle canonique ; vérifier par des tests
      dans `tests/test_web.py` : badge « client »/« prospect » correct
      après renommage, cycle de vie inchangé

## 4. Documentation

- [ ] 4.1 Documenter le fonctionnement dans
      `documentation/technique/` (catalogue, amorçage, identités dans
      `parametre`, rôle canonique) avec un schéma mermaid du cycle
      amorçage → résolution, et vérifier que la page générée par
      `outils/generer_html.py` inclut la nouvelle section
- [ ] 4.2 Documenter le comportement pour l'utilisatrice dans
      `documentation/utilisateur/` (valeurs toujours présentes, bouton
      « Retirer » désactivé, renommage autorisé) et vérifier la page HTML
      générée correspondante

## 5. Vérification d'ensemble

- [ ] 5.1 Lancer la suite complète
      `.venv/bin/python -m unittest discover -s tests` et
      `.venv/bin/pycodestyle src/ tests/` ; tous les tests passent, aucun
      avertissement de style
