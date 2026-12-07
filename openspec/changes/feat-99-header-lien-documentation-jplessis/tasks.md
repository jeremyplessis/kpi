# Tasks

## 1. URL de la documentation utilisateurice (routes.py)

- [ ] 1.1 Ajouter la méthode `_url_documentation()` dans `src/kpi/web/routes.py` (à côté de `_url_changelog()`) : `{_URL_GITHUB}/blob/{_branche_courante()}/documentation/utilisateur/README.md`, et vérifier par test que l'URL contient `github.com/jeremyplessis/kpi/blob/`, se termine par `/documentation/utilisateur/README.md` et utilise la branche courante (repli `main` si git indisponible)
- [ ] 1.2 Exposer la variable de gabarit globale `url_documentation` au montage de l'application (à côté de `url_changelog`), et vérifier par test que la valeur est bien disponible pour les gabarits

## 2. Lien « documentation » dans l'en-tête (base.html)

- [ ] 2.1 Ajouter le lien « documentation » dans la `<span>` du `<h1>` de `src/kpi/web/gabarits/base.html`, séparé du lien « changements » par « · », avec `target="_blank"` et `rel="noopener"` et le style discret existant (`color: inherit`), et vérifier par test qu'une page rendue affiche « changements · documentation » avec un `href` se terminant par `/documentation/utilisateur/README.md`
- [ ] 2.2 Vérifier par test que sans version définie (contexte de test), l'en-tête reste nu : ni parenthèse, ni lien « changements », ni lien « documentation »

## 3. Vérifications et documentation

- [ ] 3.1 Lancer la suite complète : `.venv/bin/python -m unittest discover -s tests` et `.venv/bin/pycodestyle src/ tests/` — tout doit passer
- [ ] 3.2 Vérifier le rendu réel au lancement de l'application (`.venv/bin/kpi --sans-navigateur`) : le lien ouvre la table des matières de la documentation dans un nouvel onglet
- [ ] 3.3 Signaler tout manque de documentation : la documentation technique (`documentation/technique/`) ne décrit pas l'en-tête ; si l'ajout s'y prête, ajouter une mention du lien « documentation » à côté de la description de l'en-tête (sinon le signaler à l'utilisatrice)
