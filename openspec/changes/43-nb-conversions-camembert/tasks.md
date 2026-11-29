# Tasks: Nombre de conversions en camemberts

- [ ] 1. Ajouter la branche `{% elif indicateur_selectionne == "NbConversions" %}` dans `kpi.html`, avant le bloc 3D générique, sur le modèle de la branche `RdvParCanal`
- [ ] 2. Générer un `<canvas>` par année avec labels `statut — canal` (hors « Tous »), couleurs via `getRandomColor(canal)`
- [ ] 3. Ajouter le tooltip `« statut — canal : n conversion(s) »` et le style CSS (flex wrap, repris du modèle RDV)
- [ ] 4. Ajouter des tests dans `tests/test_web.py` : camemberts par année, labels statut/canal, exclusion de « Tous », tooltip
- [ ] 5. Exécuter la suite de tests complète et pycodestyle
- [ ] 6. Synchroniser la spec `openspec/specs/consultation-kpi/spec.md` avec le delta
