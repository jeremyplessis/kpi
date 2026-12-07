# Design

## Context

La page de confirmation de suppression d'un événement
(`confirmation_suppression.html`, route `GET /evenements/<id>/supprimer`)
contient un lien de refus en dur : `href="/"`, qui mène à la liste des
dossiers. Or cette page est ouverte depuis la liste des événements d'un
dossier (`/dossier/<id>`), comme depuis l'écran de saisie. Le refus doit
ramener l'utilisateurice là d'où elle vient. Voir `proposal.md` pour la
motivation.

Le retour contextuel est déjà la règle retenue pour l'abandon du formulaire
de modification (demande 106) : abandon → écran du dossier de l'événement,
ou liste des dossiers si l'événement n'a pas de dossier. Ce change applique
le même principe au refus de suppression.

## Goals / Non-Goals

**Goals:**

- Refus de suppression (« Non ») contextuel : retour à l'écran du dossier
  de l'événement, sinon à la liste des dossiers.

**Non-Goals:**

- Ne pas toucher au flux de suppression lui-même (POST, redirection après
  suppression effective) : la suppression confirmée redirige déjà vers
  l'écran du dossier (`_rediriger_evenement`), ce comportement est conservé.
- Ne pas toucher à la confirmation de suppression d'un dossier
  (`confirmation_suppression_dossier.html`), déjà contextuelle (93).
- Ne pas introduire de paramètre d'URL `retour` : le dossier stocké de
  l'événement est la source de vérité (même choix que 105/106).

## Decisions

### 1. Lien construit dans le gabarit, sans modification des routes

`page_supprimer` transmet déjà l'objet événement au gabarit, et
`EvenementSuivi` porte `dossier_id`. Le gabarit peut donc construire le
lien de refus directement :

```jinja
{% if evenement.dossier_id %}
  <a class="discret" href="/dossier/{{ evenement.dossier_id }}">Non, revenir aux événements du dossier</a>
{% else %}
  <a class="discret" href="/">Non, revenir à la saisie</a>
{% endif %}
```

**Alternative écartée** : transmettre une URL de retour calculée dans la
route. Inutile ici : l'information est déjà disponible dans le contexte du
gabarit, et la route n'a pas d'autre raison de changer. Le changement reste
localisé dans un seul fichier.

### 2. Libellé contextuel du lien

Le libellé suit la destination, comme sur la confirmation de suppression
d'un dossier (93) : « Non, revenir aux événements du dossier » quand
l'événement est rattaché, « Non, revenir à la saisie » sinon. Un libellé
unique « Non, revenir à la saisie » pointant vers le dossier serait
trompeur.

### 3. Aucune nouvelle route, aucun paramètre de requête

Le dossier stocké de l'événement prime sur toute indication d'origine
(règle 105 : le rattachement n'est pas modifiable). La confirmation de
suppression reste accessible par une seule URL, sans dépendance à un
paramètre `retour` que l'on pourrait falsifier ou perdre.

## Risks / Trade-offs

- [Lien de refus identique à la redirection post-suppression] → Ce n'est
  pas un bug mais une cohérence voulue : refus comme suppression ramènent
  au même endroit, l'écran du dossier. La suppression seule y ajoute le
  message « enregistré ».
- [Gabarit contenant de la logique] → Un simple test de vérité sur
  `dossier_id` est le niveau de logique déjà pratiqué dans les gabarits du
  projet (ex. `confirmation_suppression_dossier.html`) ; aucune règle
  métier n'y est dupliquée.
