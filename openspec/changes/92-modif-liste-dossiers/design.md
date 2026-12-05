# Design: Onglet « Dossiers » et code couleur des statuts

## Contexte

La liste des dossiers (route « / ») affiche des cartes construites par
`DossierRepository.lister_cartes()` (champs `etat`, `ferme`) puis
marquées par `Serveur._marquer_signaux()` (champs `sans_mouvement`,
`candidat_ghost`). L'état d'un dossier est déduit par
`DossierRepository.etat_affichage()` : motif de fermeture
(`Confirmation`, `Refus`, `Ghost`) si fermé, sinon dernier événement
marquant ou « Demande ». Le filtre Jinja `classe_statut` (routes.py)
montre le mécanisme à suivre pour un filtre de classe CSS.

## Décisions

### D1 — Détermination du statut affichable

Le statut couleur d'une carte se déduit des champs existants, sans
nouvelle requête SQL (règle Repository inchangée) :

- `ghoste` : `ferme` et `etat == "Ghost"` ;
- `ferme` (neutre) : `ferme` et `etat` ∈ {"Confirmation", "Refus"} ;
- `candidat_ghost` : signal existant (ouvert, inactif ≥ seuil ghost) ;
- `sans_mouvement` : signal existant (ouvert, seuil alerte ≤ inactivité
  < seuil ghost) ;
- `en_cours` : ouvert sans signal.

Priorité d'application : `ghoste` > `ferme` > `candidat_ghost` >
`sans_mouvement` > `en_cours`. Les signaux d'inactivité ne
s'appliquent qu'aux dossiers ouverts (R8 existant), donc aucune
ambiguïté avec les statuts fermés.

### D2 — Filtre Jinja `classe_etat_dossier`

Comme `classe_statut`, un filtre nommé `classe_etat_dossier` prend la
carte (dict) et retourne la classe CSS : `carte-ghoste`,
`carte-ferme`, `carte-candidat-ghost`, `carte-sans-mouvement` ou
`carte-en-cours`. Il est enregistré dans
`Serveur._construire_application()` à côté de `classe_statut`. La
carte est typée `dict` ; les clés manquantes replient sur
`carte-en-cours` (robustesse pour les gabarits partiels).

### D3 — Code couleur (palette officielle, validé par l'utilisatrice)

| Statut | Liseré gauche (4 px) | Fond | Détail |
|---|---|---|---|
| en cours | #ABA857 (vert clair foncé) | #E8E6D0 (vert clair très clair) | texte normal |
| sans mouvement | #92AFA6 (bleu foncé) | #E3E8E3 (bleu clair) | badge bleu |
| candidat au ghosting | #DAB941 (jaune foncé) | #F1E3A1 (jaune clair) | badge jaune |
| fermé | #B4B6B1 (sapin clair) | #EAE6DC (beige foncé) | texte atténué #757B74 |
| ghosté | #DAB941 (jaune foncé) | #F1EAC9 (jaune, nuance très claire) | badge jaune foncé, texte #353F38 |

Choix assumés :
- « candidat au ghosting » et « ghosté » partagent la famille jaune :
  le candidat est en route vers le ghosting ; le badge (texte) et la
  teinte de fond distinguent les deux.
- « fermé » est volontairement discret (nuances de beige/sapin) pour
  que les dossiers actifs dominent visuellement la liste.
- Toutes les couleurs proviennent des nuances répertoriées dans
  `base.html` (variables `--*`), conformément à la spécification
  `charte-graphique`. Les couleurs hors palette (#d97706, #fffbeb,
  #dc2626, #fef2f2) disparaissent.

### D4 — Renommage de l'onglet

Uniquement le libellé du lien de navigation dans `base.html`
(« Evénements » → « Dossiers »). Les routes (`/`, `/evenements/nouveau`,
etc.), la variable `onglet_actif = "evenements"` et le nom des
gabarits restent inchangés pour ne pas casser liens, tests et
signets : le renommage est purement cosmétique.

### D5 — Écran du dossier

`dossier_detail.html` réutilise les mêmes classes de liseré pour son
en-tête (`.entete-dossier`), afin que le code couleur soit cohérent
entre la liste et l'écran de détail.

## Risques et mitigations

- **Lisibilité** : fonds clairs + texte sapin #353F38 partout, la
  charte impose le vert sapin sur fonds clairs ; contraste vérifié
  dans les tests de présence de classes, et visuellement au test
  manuel.
- **Régression des tests existants** : `tests/test_web.py` vérifie
  le libellé « Evénements » de l'onglet et les classes
  `candidat-ghost`/`sans-mouvement` : ils sont mis à jour dans la
  même passe.
