# Design: Remontée automatique des informations de la personne dans « + Dossier »

## Contexte

Le formulaire « + Dossier » (gabarit `nouveau_dossier.html`, routes
`page_nouveau_dossier` et `creer_dossier`) propose déjà les noms
connus via une `<datalist>`. Mais une fois le nom choisi, les champs
téléphone, email et statut restent vides, et `creer_dossier` ignore
les coordonnées saisies pour une personne existante
(`_verifier_coordonnees` retourne sans contrôle dès que le nom
normalisé est connu ; `obtenir_ou_creer` n'est appelé que pour une
personne nouvelle).

Les briques nécessaires existent déjà :

- `PersonneRepository.normaliser_nom` / `trouver_par_nom_normalise`
  (minuscules, accents NFKD retirés, espaces supprimés) ;
- `PersonneRepository.obtenir` (coordonnées) et
  `definir_coordonnees` (mise à jour, refus du téléphone d'une
  autre personne via `TelephoneUtiliseError`) ;
- `DossierRepository.statut_derive` (« client » définitif une fois
  la date de passage client renseignée, sinon statut du dernier
  événement — demande 89).

## Objectifs / Non-objectifs

Objectifs :

- faire remonter à l'écran, sans rechargement, les informations d'une
  personne reconnue par nom normalisé ;
- permettre la correction des coordonnées d'une personne existante
  directement depuis « + Dossier », sans risque d'écraser des
  coordonnées par une saisie vide.

Non-objectifs :

- ne pas toucher au formulaire d'événement (`saisie.html`) ni à son
  pré-remplissage par `?personne=` ;
- ne pas modifier le schéma de la base ni les règles du cycle de vie
  prospect/client (demande 89) ;
- ne pas rendre les champs lecture seule : choix validé par
  l'utilisatrice (champs éditables, valeurs prises en compte à
  l'enregistrement).

## Décisions

### D1 — Remontée côté client sans HTMX ni nouvelle route

Deux options :

1. HTMX : écouter le champ nom, interroger une nouvelle route
   (ex. `GET /dossier/personne?nom=...`) retournant un fragment
   pré-rempli ;
2. embarquer les données des personnes dans la page et faire la
   correspondance en JavaScript inline.

L'option 2 est retenue : l'application est locale et mono-utilisatrice
(l'ordre de grandeur du référentiel `personne` est la centaine de
lignes), aucun gabarit n'utilise HTMX aujourd'hui (seul Chart.js est
servi dans `static/`), et l'option 1 imposerait de vendoriser
`htmx.min.js`, une route et un gabarit de fragment pour un bénéfice
nul à cette échelle. Sans rechargement, la saisie reste instantanée.

Le contexte du formulaire « + Dossier » transmet en outre une liste
d'objets `{cle, telephone, email, statut}` où `cle` est le nom
normalisé calculé par `PersonneRepository.normaliser_nom` et `statut`
le statut dérivé (`DossierRepository.statut_derive`). Elle est
sérialisée en JSON dans une balise `<script type="application/json">`
du gabarit, à côté d'un petit script d'écoute du champ `#personne`
(événement `input`).

### D2 — Normalisation identique en Python et en JavaScript

La clé de correspondance doit être la même que l'anti-doublon :
minuscules, accents retirés (NFKD), espaces supprimés. Le script
inline reproduit `normaliser_nom` :

```javascript
const cle = (v) => v.normalize('NFKD')
  .replace(/[\u0300-\u036f]/g, '')
  .toLowerCase().replace(/\s+/g, '');
```

La donnée embarquée porte déjà la clé calculée côté serveur : le
JavaScript ne fait que comparer. Toute évolution de la règle de
normalisation se fait côté Python, le gabarit n'a qu'à consommer la
clé fournie.

### D3 — Remplir, vider, mais ne jamais verrouiller

Sur correspondance : téléphone, email et statut prennent les valeurs
de la personne, statut dérivé compris. Sur non-correspondance : les
trois champs sont vidés (le nom saisit alors une nouvelle personne).
Les champs restent éditables dans tous les cas — l'utilisatrice peut
corriger un téléphone obsolète dès la reconnaissance du nom. Sans
JavaScript, le formulaire fonctionne comme aujourd'hui : saisie
manuelle, remontée absente, aucune erreur bloquante.

Le remplissage ne touche pas le nom : la casse/accents saisis sont
reprise par `creer_dossier` comme aujourd'hui (nom canonique de la
fiche si le nom normalisé correspond).

### D4 — Prise en compte des coordonnées à l'enregistrement, champ vide = inchangé

`creer_dossier` met à jour les coordonnées d'une personne existante
uniquement si le champ correspondant est non vide : le téléphone ou
l'email soumis remplace la valeur enregistrée, un champ vide la
laisse intacte. Sans cette règle, un écran sans JavaScript (ou une
soumission directe) effacerait des coordonnées légitimes.

Concrètement : pour une personne existante, `obtenir` relit les
coordonnées enregistrées, `definir_coordonnees` est appelé avec
`telephone or telephone_enregistre` et `email or email_enregistre`.
Pour une personne nouvelle, le comportement actuel est conservé.

### D5 — Validation du téléphone étendue aux personnes existantes

`_verifier_coordonnees` ne court-circuite plus le contrôle quand le
nom normalisé est connu : le téléphone saisi est refusé s'il est
porté par une **autre** personne que celle visée (le téléphone de la
personne elle-même, tel que remonté puis resoumis, reste valide). Le
contrôle s'appuie sur le repository (pattern Repository respecté) ;
le message d'erreur reprend la formulation existante de
`TelephoneUtiliseError`. La sauvegarde reste protégée en second
recours par l'exception levée par `definir_coordonnees`, déjà prise
en charge par `creer_dossier`.

### D6 — Données embarquées uniquement pour l'écran « + Dossier »

`_contexte_formulaire` est partagé avec le formulaire d'événement ;
la liste des coordonnées n'est ajoutée que par `page_nouveau_dossier`
et `_reafficher_nouveau_dossier`, pour ne pas alourdir les autres
écrans de données inutilisées (et éviter d'exposer les coordonnées
sur des pages qui n'en ont pas besoin).

## Risques / Rejet de risques

- [La normalisation JS diverge de Python] → la clé est calculée côté
  serveur et transportée dans la donnée ; le JS ne fait que comparer
  des chaînes.
- [JavaScript désactivé ou indisponible] → dégradation douce : pas de
  remontée, formulaire et validations serveur identiques ; un champ
  vide laisse les coordonnées inchangées (D4).
- [Mise à jour involontaire des coordonnées] → seul un champ non vide
  met à jour ; le téléphone remonté puis soumis tel quel écrit la
  même valeur (idempotent).
- [Volume de données embarquées] → sans objet à l'échelle du projet
  (base locale, centaines de personnes au plus) ; si le besoin
  apparaissait, basculer sur une requête HTMX (option écartée en D1).

## Plan de migration

Aucun changement de schéma, aucune donnée migrée : déploiement par
simple mise à jour de l'application. Retour arrière = restaurer la
version précédente ; aucune donnée écrite par la nouvelle version
n'est structurellement incompatible (mises à jour de coordonnées
via `definir_coordonnees` uniquement).
