# Design: Suppression d'un dossier depuis la liste

## Contexte

La liste des dossiers (`evenements.html`, route « / ») affiche des
cartes construites par `DossierRepository.lister_cartes()`. Chaque
carte est aujourd'hui un `<a>` unique couvrant toute la carte.
L'application possède déjà un pattern de suppression sécurisée pour
les événements : page de confirmation en GET
(`/evenements/{id}/supprimer` → `confirmation_suppression.html`),
puis suppression en POST avec `_verifier_origine()` et transaction
(`valider()` / `annuler()`). Au démarrage,
`Serveur._rattacher_orphelins()` rattache tout événement sans dossier
(`dossier_id` NULL) à un dossier reconstruit : détacher les
événements au lieu de les supprimer ferait donc ressusciter le
dossier au prochain démarrage.

## Décisions

### D1 — Sémantique de suppression : cascade complète

La suppression supprime le dossier **et** ses événements, dans une
même transaction. La personne est conservée (elle peut porter
d'autres dossiers ; les coordonnées sont des données de référence
durables). Ce choix, validé par l'utilisatrice, est le seul cohérent
avec le rattachement automatique des orphelins (R1-R7 existant) :
des événements détachés reconstruiraient un dossier au démarrage
suivant.

`DossierRepository.supprimer(_identifiant)` :
- `DELETE FROM suivi_activite WHERE dossier_id = ?` puis
  `DELETE FROM dossier WHERE id = ?` ;
- lève `ValueError` si le dossier n'existe pas (même contrat que
  `SuiviRepository.supprimer`) ;
- aucune validation interne : la route valide ou annule la
  transaction, conformément au pattern Repository du projet.

### D2 — Icône « corbeille » sur chaque carte

Un lien ne peut pas en contenir un autre en HTML valide : la carte
`<a class="carte-dossier">` est enveloppée dans un conteneur
`<article class="enveloppe-carte-dossier">`. Le conteneur porte le
liseré et la classe de statut existants (`classe_etat_dossier`) ;
à l'intérieur, le `<a>` principal (contenu de la carte, lien vers
`/dossier/{id}`) et un lien-icône `<a class="supprimer-dossier">`
positionné en absolu dans le coin supérieur droit, portant l'icône
🗑️ et un `aria-label` explicite (« Supprimer le dossier de X »).
Toute la palette et le mécanisme de statut existants sont conservés
à l'identique (spécification 92 non régressée).

L'écran du dossier (`dossier_detail.html`) porte la **même icône**,
à droite du nom de la personne dans l'en-tête (`.entete-dossier`)
— amendement demandé au test manuel : le même lien
`/dossier/{id}/supprimer`, le même `aria-label`, un simple lien
à côté du `<strong>` du nom (aucun lien imbriqué ici). La classe
`supprimer-dossier` est réutilisée avec un positionnement en flux
(`position: static`) dans l'en-tête, contre absolu sur les cartes.

### D3 — Confirmation par page dédiée (pas de boîte de dialogue JS)

Conformément au pattern éprouvé des événements :
- `GET /dossier/{id}/supprimer` → gabarit
  `confirmation_suppression_dossier.html`, 404 si dossier inconnu ;
- la page rappelle personne, prestation, date d'ouverture, état et
  **nombre d'événements** qui seront supprimés avec le dossier, plus
  un avertissement « Cette action est irréversible » ;
- **retour contextuel** (amendement du test manuel) : l'icône de
  l'écran du dossier passe `?retour=dossier` ; le lien « Non » de la
  confirmation ramène alors à `/dossier/{id}` (libellé « Non,
  revenir au dossier ») ; sans le paramètre (icône d'une carte de
  la liste), il ramène à `/` (« Non, revenir aux dossiers ») ;
- `POST /dossier/{id}/supprimer` → `_verifier_origine()`, appel du
  repository, `valider()` (ou `annuler()` en erreur), redirection
  vers « / » avec le paramètre existant `message_info`
  (`/?message_info=Dossier supprimé.`) ;
- `evenements.html` affiche déjà un bandeau pour `message_info` :
  aucun changement de gabarit n'est nécessaire pour le bandeau.

Aucun JavaScript : cohérent avec la stack HTMX-light du projet et
la règle « la suppression ne se fait jamais en un clic depuis la
liste ».

### D4 — Impact sur les indicateurs

Les événements supprimés disparaissent des calculs KPI (demandes,
réponses, ghosting) : c'est le comportement attendu, le dossier
supprimé étant considéré comme une erreur de saisie. Aucun
indicateur n'est modifié ; les valeurs témoins des tests utilisent
des données synthétiques.

## Risques et mitigations

- **Perte de données irréversible** : cascade assumée et validée ;
  la page de confirmation énumère précisément ce qui sera supprimé
  (nombre d'événements) avant tout clic.
- **HTML invalide (lien dans lien)** : conteneur `<article>` + deux
  liens frères ; testé par un test web vérifiant la structure.
- **Click accidentel sur l'icône** : l'icône ne supprime rien, elle
  mène à la page de confirmation ; seul le bouton « Oui, supprimer »
  déclenche le POST.
- **Suppression d'un dossier fermé (Ghost, Refus…)** : autorisée
  comme pour un dossier ouvert — mêmes règles, mêmes garde-fous.
