# Tasks: Supprimer un dossier depuis la liste des dossiers

## 1. Repository

- [ ] 1.1 Ajouter `DossierRepository.supprimer(self, _identifiant: int) -> None` dans `src/kpi/bdd/modeles.py` : `DELETE FROM suivi_activite WHERE dossier_id = ?` puis `DELETE FROM dossier WHERE id = ?`, lève `ValueError` si le dossier n'existe pas, sans validation interne (transaction gérée par la route) — verify : tests dans `tests/test_bdd.py` (dossier + événements supprimés, personne conservée, dossier inconnu → ValueError)
- [ ] 1.2 Ajouter si besoin un comptage des événements d'un dossier (réutilisable pour la page de confirmation, ex. `SuiviRepository.lister_par_dossier` existant ou `DossierRepository` équivalent) — verify : test de lecture du nombre d'événements

## 2. Routes

- [ ] 2.1 Déclarer `GET /dossier/{_identifiant}/supprimer` et `POST /dossier/{_identifiant}/supprimer` dans `_configurer_routes()` (`src/kpi/web/routes.py`) — verify : test web 404 pour un dossier inconnu
- [ ] 2.2 Implémenter `page_supprimer_dossier` (GET) : lit le dossier, 404 si inconnu, rend `confirmation_suppression_dossier.html` avec personne, prestation, date d'ouverture, état et nombre d'événements — verify : test web du contenu de la page
- [ ] 2.3 Implémenter `supprimer_dossier` (POST) : `_verifier_origine()`, `DossierRepository.supprimer()`, `valider()` / `annuler()` en erreur, redirection vers `/` avec `?message=dossier_supprime` — verify : tests web (suppression effective, rejet d'une origine invalide, redirection)
- [ ] 2.4 Afficher le bandeau « Dossier supprimé. » dans `evenements.html` quand le paramètre `message=dossier_supprime` est présent — verify : test web de la redirection et du bandeau

## 3. Gabarits et CSS

- [ ] 3.1 `evenements.html` : envelopper chaque carte dans `<article class="enveloppe-carte-dossier {{ _carte | classe_etat_dossier }}">` contenant le `<a>` principal (inchangé) et un lien-icône `<a class="supprimer-dossier" href="/dossier/{{ _carte.id }}/supprimer" aria-label="Supprimer le dossier de {{ _carte.personne }}">🗑️</a>` — verify : test web (présence de l'icône par carte, aria-label, pas de lien imbriqué)
- [ ] 3.2 `base.html` : CSS du conteneur (liseré et statut reportés sur l'enveloppe), positionnement absolu de l'icône en haut à droite de la carte, couleurs de la palette de la charte uniquement — verify : lecture du CSS, aucune couleur hors palette
- [ ] 3.3 Créer `confirmation_suppression_dossier.html` (même structure que `confirmation_suppression.html`) : récapitulatif du dossier, nombre d'événements, avertissement d'irréversibilité, bouton « Oui, supprimer » / lien « Non, revenir aux dossiers » — verify : test web du rendu

## 4. Tests et vérifications

- [ ] 4.1 Étendre `tests/test_bdd.py` : suppression cascade (dossier + événements), personne conservée, autres dossiers intacts, dossier inconnu → ValueError — verify : `.venv/bin/python -m unittest discover -s tests`
- [ ] 4.2 Étendre `tests/test_web.py` : icône sur chaque carte (href + aria-label), page de confirmation (contenu + 404), POST de suppression (redirection + bandeau), origine invalide rejetée, carte absente de la liste après suppression, non-régression du lien principal des cartes — verify : `.venv/bin/python -m unittest discover -s tests`
- [ ] 4.3 `.venv/bin/pycodestyle src/ tests/` — verify : aucune erreur PEP 8

## 5. Documentation

- [ ] 5.1 Mettre à jour `documentation/utilisateur/` : guide de l'écran des dossiers — comment supprimer un dossier (icône, confirmation, portée de la suppression, irréversibilité) — verify : lecture du guide
- [ ] 5.2 Mettre à jour `documentation/technique/` : route, repository `supprimer`, sémantique cascade et cohérence avec le rattachement des orphelins, schéma mermaid du flux de confirmation — verify : lecture de la doc technique
