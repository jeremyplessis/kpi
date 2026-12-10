# Proposal: Supprimer un dossier depuis la liste des dossiers

## Why

La liste des dossiers (écran « Dossiers », route « / ») ne permet
aucune suppression : un dossier créé par erreur — par exemple un
doublon ou un dossier de test — reste définitivement dans la liste et
fausse les indicateurs. L'utilisatrice veut pouvoir supprimer un
dossier directement depuis la liste, à l'aide d'une icône dédiée sur
chaque carte, avec une demande de confirmation pour éviter toute
erreur de manipulation.

## What Changes

- **Nouveau** : chaque carte de dossier de la liste porte une icône
  « corbeille » (🗑️) qui mène à une page de confirmation de
  suppression. L'écran d'un dossier porte la même icône, à droite
  du nom de la personne dans son en-tête (amendement demandé au
  test manuel).
- **Nouveau** : la page de confirmation rappelle les informations du
  dossier (personne, prestation, date d'ouverture, nombre
  d'événements contenus) et propose « Oui, supprimer » ou
  « Non, revenir aux dossiers ».
- **Nouveau** : la suppression est définitive et **en cascade** :
  le dossier **et tous les événements qu'il contient** sont
  supprimés. La personne n'est pas supprimée (elle peut avoir d'autres
  dossiers ou événements). Choix validé par l'utilisatrice.
- **Nouveau** : après suppression, l'utilisatrice revient à la liste
  des dossiers avec un bandeau « Dossier supprimé. ».
- **Non régressé** : la carte reste cliquable vers l'écran du dossier
  (l'icône est un lien distinct, imbriqué correctement en HTML) ;
  suppression d'événement, filtres, pagination, alertes et routes
  existantes inchangés.
- **Sécurité** : comme toute écriture, le POST de suppression vérifie
  l'en-tête `Origin` (`_verifier_origine`).

Fichiers touchés : `src/kpi/bdd/modeles.py`
(`DossierRepository.supprimer`), `src/kpi/web/routes.py` (routes
GET/POST `/dossier/{id}/supprimer`, message de retour),
`src/kpi/web/gabarits/evenements.html` (icône + bandeau),
`src/kpi/web/gabarits/confirmation_suppression_dossier.html` (nouveau),
`src/kpi/web/gabarits/base.html` (CSS de l'icône),
`tests/test_bdd.py`, `tests/test_web.py`, documentation utilisateur et
technique.
