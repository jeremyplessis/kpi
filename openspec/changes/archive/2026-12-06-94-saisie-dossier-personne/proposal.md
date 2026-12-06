# Proposal: Remontée automatique des informations de la personne dans le formulaire « + Dossier »

## Why

Dans le formulaire « + Dossier », lorsque l'utilisatrice saisit le nom
d'une personne déjà connue, les champs téléphone, email et statut
restent vides : les informations déjà enregistrées ne remontent pas à
l'écran. L'utilisatrice doit les chercher ailleurs (écran du dossier,
liste) pour les ressaisir — ou créer le dossier sans les vérifier.
Pire, les coordonnées saisies pour une personne existante sont
aujourd'hui silencieusement ignorées à l'enregistrement, ce qui
surprend et empêche de corriger un téléphone obsolète depuis ce
formulaire.

## What Changes

- **Modifié** : dans le formulaire « + Dossier », dès que le nom saisi
  correspond à une personne connue (comparaison par nom normalisé,
  même règle que l'anti-doublon), les champs téléphone, email et
  statut se remplissent automatiquement avec les informations de la
  personne : téléphone et email enregistrés, statut **dérivé**
  (« client » si la personne est devenue cliente, sinon statut du
  dernier événement). Si le nom redevient inconnu, les champs
  redeviennent vides et éditables.
- **Modifié** : à l'enregistrement d'un dossier pour une personne
  existante, les coordonnées saisies sont **prises en compte** :
  un téléphone ou un email non vide met à jour les coordonnées de la
  personne ; un champ vide laisse les coordonnées enregistrées
  inchangées. Le contrôle d'unicité du téléphone s'applique alors
  aussi aux personnes existantes (refus si le téléphone appartient à
  une autre personne).
- **Inchangé** : le champ statut alimente le `statut_contact` du
  premier événement comme aujourd'hui ; la création d'une personne
  nouvelle avec ses coordonnées et le contrôle d'unicité du téléphone
  pour une personne nouvelle ne changent pas.

## Capabilities

### New Capabilities

- (aucune)

### Modified Capabilities

- `contacts-dossiers` : le bloc « Personne » du formulaire
  « + Dossier » (R1) passe d'une saisie ignore-si-existante à une
  remontée automatique des informations connues et à une mise à jour
  effective des coordonnées à l'enregistrement.

## Impact

- `src/kpi/web/gabarits/nouveau_dossier.html` : remontée automatique
  (données des personnes embarquées dans la page et petit script
  d'écoute du champ nom), textes d'aide mis à jour.
- `src/kpi/web/routes.py` : contexte du formulaire « + Dossier »
  (données des personnes), validation des coordonnées étendue aux
  personnes existantes, mise à jour des coordonnées à la création du
  dossier.
- `src/kpi/bdd/modeles.py` : méthode de lecture des personnes avec
  coordonnées et statut dérivé si le contexte existant ne la fournit
  pas.
- Tests : `tests/test_web.py` (remontée dans la page, mise à jour des
  coordonnées, refus du téléphone d'une autre personne).
- Documentation : guide utilisateur de la saisie du suivi et
  documentation technique.
