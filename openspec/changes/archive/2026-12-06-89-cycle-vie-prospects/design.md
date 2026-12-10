# Design: cycle de vie des prospects — passage automatique en « client »

## Contexte

Le statut affiché d'une personne est dérivé
(`DossierRepository.statut_derive`) : c'est le `statut_contact` du
dernier événement connu (ordre de saisie). `personne.date_passage_client`
n'est aujourd'hui renseignée que par le premier événement portant
`statut_contact = "client"` (`SuiviRepository._maj_passage_client`,
jamais écrasée). Les règles de fermeture des dossiers
(`SuiviRepository._maj_fermeture_dossier`, appelée par `ajouter` et
`mettre_a_jour`) ferment un dossier sur action publique « Refus »
ou action photographe « Confirmation » ; tout autre ajout rouvre le
dossier. Enfin, `Serveur._rattacher_orphelins()` (routes.py) montre
le pattern de migration rétroactive idempotente au démarrage.

Décisions validées par l'utilisatrice : **client définitif**
(sticky), **« Paiement » ferme aussi le dossier**, **date de
fermeture du dossier** comme date de passage client.

## Décisions

### D1 — Dossier « abouti » et déclencheur en direct

Un dossier est abouti s'il est fermé (`fermeture_motif IS NOT NULL`)
et contient au moins un événement avec action photographe
« Confirmation » ou « Paiement ». Nouvelle constante partagée :

- `DossierRepository.ACTIONS_ABOUTISSANTES = ("Confirmation", "Paiement")`

`_maj_fermeture_dossier` (chemins `ajouter` **et** `mettre_a_jour`)
est étendue : l'action photographe « Paiement » ferme le dossier
avec le motif « Confirmation » (réutilisé : il signifie
« dossier abouti » dans `MOTIFS_FERMETURE`), exactement comme
« Confirmation ».

Après application des règles de fermeture, un nouveau crochet
`_maj_passage_client_dossier(_dossier_id)` vérifie si le dossier
est abouti ; si oui, il inscrit
`enregistrer_passage_client(personne du dossier, fermeture_date)`.
La personne du dossier (`dossier.personne_id`) fait foi, pas celle
de l'événement, pour rester cohérent avec le modèle « un dossier =
une personne ». `enregistrer_passage_client` n'écrit que si la date
est NULL : l'idempotence et la conservation de la première date sont
garanties sans nouveau code.

Cas limites couverts par le crochet (et non par le seul retour de
`fermer()`) : un événement « Confirmation »/« Paiement » ajouté à un
dossier **déjà fermé** (Ghost, Refus) ne referme rien mais rend le
dossier abouti → passage client ; un dossier rouvert reste abouti
pour la personne déjà cliente (sticky, rien à faire).

### D2 — Statut dérivé sticky

`statut_derive(_personne_id)` devient : si
`personne.date_passage_client` est renseignée → « client » ;
sinon, comportement inchangé (dernier `statut_contact` saisi, ou
vide). C'est ce seul endroit qui alimente les étiquettes
`badge-prospect`/`badge-client` (cartes, en-tête de dossier) : aucun
gabarit ni filtre Jinja à modifier, la charte graphique (spéc. 92)
n'est pas régressée. Les indicateurs (`kpi/indicateurs.py`) lisent
le `statut_contact` **des événements** et ne dépendent pas de
`statut_derive` : ils ne sont pas impactés.

### D3 — Reprise des données existantes au démarrage

Nouvelle méthode `DossierRepository.reprendre_dossiers_aboutis() ->
tuple[int, int]` (nb dossiers fermés rétroactivement, nb personnes
passées clientes), rejouant la logique en direct sur l'existant :

1. dossiers ouverts (`fermeture_motif IS NULL`) contenant un
   événement photographe aboutissant → `fermer(dossier,
   "Confirmation", date du premier événement aboutissant, par date
   puis ordre de saisie)` — le même dateur que le déclencheur en
   direct (la fermeture en direct porte la date de l'événement
   déclencheur, qui devient `fermeture_date`) ;
2. dossiers aboutis (fermés + contenant un événement aboutissant) →
   `enregistrer_passage_client(personne, fermeture_date)` si NULL.

Appelée au démarrage par `Serveur._reprendre_cycle_vie()`
(routes.py), juste après `_rattacher_orphelins()` : les orphelins
d'abord reconstruits en dossiers, puis les dossiers aboutis traités.
Transaction `valider()` en fin de passe, `fermer()` de la connexion
en `finally` (pattern existant). Idempotente par construction :
`fermer()` n'écrit que si `fermeture_motif IS NULL`,
`enregistrer_passage_client` n'écrit que si la date est NULL. Aucun
changement de `SCHEMA` (toutes les colonnes existent).

`outils/rattacher_dossiers.py` reste inchangé (compagnon de lecture
du rattachement) ; aucun outil dédié n'est ajouté, la reprise est
intégrée et invisible pour l'utilisatrice.

### D4 — Tests et non-régression

Valeurs témoins calculées à la main dans les docstrings des tests
(convention projet). Points de non-régression explicites :
fermeture Refus/Ghost sans aboutissement, réouverture par nouvel
événement, événement client ultérieur ne changeant pas
`date_passage_client`, dossiers ouverts sans aboutissement non
touchés par la passe, seconde passe sans effet.

```mermaid
flowchart TD
    A[Événement ajouté/modifié] --> B{_maj_fermeture_dossier}
    B -->|Refus public| C[fermer motif Refus]
    B -->|Confirmation ou Paiement photographe| D[fermer motif Confirmation]
    B -->|autre| E[rouvrir_si_ferme]
    C --> F{dossier abouti ?}
    D --> F
    E --> F
    F -->|fermé + Confirmation/Paiement| G[date_passage_client = fermeture_date]
    F -->|non| H[aucun passage client]
    G --> I[statut dérivé = client définitif]
```
