# ✍️ Guide : saisir le suivi d'activité

Ce guide explique comment utiliser l'écran de saisie de l'application KPI, qui
remplace la saisie manuelle dans le classeur Excel. Il ne suppose aucune
connaissance technique.

## ▶️ Démarrer l'application

Double-cliquez sur le fichier **`KPI.command`** à la racine du projet : le lanceur
met l'application à jour si besoin (et prépare automatiquement son environnement,
même si uv doit encore être installé ou si le dossier du projet a été déplacé),
puis ouvre automatiquement votre navigateur sur l'écran de saisie.

- L'application n'est accessible que depuis cet ordinateur : rien n'est exposé
  sur Internet.
- Pour arrêter l'application : fermez la fenêtre du Terminal.

> 💡 **Sauvegarde** : pour sauvegarder vos données, il suffit de copier le fichier
> `kpi.sqlite3` (à la racine du projet) — il contient tout le suivi.

## ✍️ Saisir un événement

**Parcours de saisie, étape par étape** :

```mermaid
flowchart TD
    A["🏠 Double-clic sur KPI.command<br/>le navigateur s'ouvre sur la saisie"] --> B["👀 Voir les derniers événements"]
    B --> C["➕ Cliquer sur « Ajouter un événement »"]
    C --> D["📝 Remplir le formulaire<br/>(3 groupes : qui et quand,<br/>la demande, la réponse)"]
    D --> E{"Tout est correct ?"}
    E -- "non" --> F["⚠️ Message d'erreur<br/>la saisie est conservée"]
    F --> D
    E -- "oui" --> G["💾 Enregistrer"]
    G --> H["✅ Événement ajouté en haut de la liste<br/>le nom de la personne est conservé"]
    H --> I{"Autre événement pour<br/>la même personne ?"}
    I -- "oui" --> C
    I -- "non" --> J["👤 « nouvelle personne »<br/>ou « Fermer » le formulaire"]
```

> **Exemple concret** : Léa, contactée via Instagram, demande un devis pour un
> mariage en juin. Cliquez sur « Ajouter un événement », laissez la date du jour,
> tapez « Léa » dans le champ personne (elle est créée automatiquement), choisissez
> « prospect », puis dans « La demande » : prestation « Mariage », action du contact
> « Demande », canal « instagram », provenance « Instagram ». Enregistrez : la ligne
> apparaît en haut des derniers événements. Le champ personne reste pré-rempli sur
> « Léa » : quand elle vous répond, ajoutez directement un deuxième événement.

L'écran se présente autour de la liste des **Derniers événements**, qui occupe toute
la largeur par défaut. Le formulaire de saisie est **masqué** : un bouton
« + Ajouter un événement » en haut de la liste l'affiche (la page se réorganise alors
en deux colonnes). Un lien « Fermer » permet de le masquer à nouveau. Après un
enregistrement, le formulaire reste visible pour enchaîner la saisie du même dossier.
Il est organisé en trois groupes :

| Groupe | Champs |
|---|---|
| Qui et quand | date (pré-remplie avec le jour même), personne, téléphone, email, statut |
| La demande | prestation, détail, dossier, action du contact, canal, provenance |
| La réponse de la photographe | action, canal de réponse, commentaire |

Points importants :

- **Personne** : le champ propose les noms déjà connus pendant la frappe ; un nom
  absent de la liste est créé automatiquement, aucune manipulation séparée n'est
  nécessaire ;
- **Téléphone et email** : ces deux champs ne sont enregistrés que si la personne
  est **nouvelle**. Pour une personne déjà connue, ils sont sans effet (ses
  coordonnées ne sont jamais écrasées par la saisie). Un téléphone déjà porté par
  un autre contact est refusé avec un message ;
- **Dossier** : un dossier représente une demande suivie de bout en bout. Sur
  « — Automatique — » (valeur par défaut), tout se fait tout seul :
  - une action **Demande** ou **Réservation** ouvre un nouveau dossier ;
  - n'importe quel autre événement rejoint le dossier en cours du contact ;
  - le dossier se clôture tout seul dès qu'un événement porte un **Refus** du
    contact ou une **Confirmation** de la photographe : la demande suivante
    ouvrira alors un nouveau dossier.
  La liste propose aussi de choisir explicitement un dossier existant du contact
  (le dossier en cours est présélectionné quand le nom est pré-rempli) ;
- **Listes déroulantes** : elles sont modifiables à tout moment via le lien
  « Listes » dans la barre de navigation (voir ci-dessous) ;
- **Enregistrement** : après un enregistrement, le formulaire se réinitialise mais
  **garde le nom de la personne** : pour saisir plusieurs événements concernant le
  même contact, on enchaîne sans retaper le nom. Un lien « nouvelle personne »
  réinitialise ce nom ;
- **Statut « client »** : la première fois qu'un événement d'un contact porte le
  statut « client », la date est mémorisée une bonne fois pour toutes (elle
  n'est jamais modifiée ensuite) ;
- **Validation** : si un champ obligatoire manque ou si la date est incorrecte,
  l'enregistrement est refusé avec un message explicatif et **la saisie est
  intégralement conservée** : rien n'est perdu, on corrige et on enregistre à
  nouveau.

## 📋 Les derniers événements

Le tableau affiche les interactions les plus récentes **en premier** (tri par date
décroissante). La liste est **paginée** (10 événements par page) avec des liens
« Précédent » / « Suivant » en dessous du tableau.

Chaque ligne propose, en première colonne à gauche :

- **Modifier** : ré-ouvre le formulaire pré-rempli avec les valeurs de l'événement,
  avec un bouton « Enregistrer la correction » ;
- **Supprimer** : affiche d'abord un écran de confirmation (date et personne
  concernées), car la suppression est définitive.

La colonne **Commentaire** revient à la ligne automatiquement, même les mots très
longs (URL) ; de plus, un survol de la souris affiche le commentaire intégral dans
une infobulle.

### 🔎 Filtrer et trier

- une barre de filtres au-dessus du tableau permet de ne garder que les lignes
  correspondant à un texte : personne, statut, action du contact, canal, réponse de
  la photographe, commentaire. La recherche ne tient pas compte de la casse ;
  plusieurs filtres se combinent ; le lien « Effacer les filtres » remet la liste
  à plat ;
- chaque en-tête de colonne est un lien de tri : cliquer une fois trie par ordre
  croissant, cliquer à nouveau inverse le sens (une flèche ▲ ou ▼ indique le tri
  actif). Les filtres restent actifs quand on change de tri, et inversement.

## 🎛️ Paramétrer les listes

La page « Listes » (lien « Listes » dans la barre de navigation en haut de page)
permet de maintenir les valeurs des listes déroulantes : statuts, prestations,
détails, actions, canaux, provenances.

- **Ajouter** : la valeur apparaît immédiatement dans les listes du formulaire ;
- **Renommer** : la nouvelle valeur remplace l'ancienne partout, y compris dans les
  événements déjà enregistrés (pratique pour corriger une faute de frappe) ;
- **Retirer** : la valeur disparaît des listes — **sauf si des événements l'utilisent
  encore** : dans ce cas le retrait est refusé et un message indique combien
  d'événements sont concernés. Renommez-la d'abord si besoin, ou laissez-la en
  place. Ré-ajouter plus tard le même nom remet la valeur dans la liste.

Chaque valeur affiche le nombre d'événements qui l'utilisent, pour décider en
connaissance de cause.

## 🔒 Garanties et sécurité

- les données sont enregistrées dans le fichier `kpi.sqlite3` au moment même de
  l'enregistrement : une coupure de courant ne perd pas une saisie validée ;
- les textes saisis (commentaires, noms) sont affichés tels quels sans jamais être
  interprétés comme du code ;
- une adresse d'événement inexistante (lien périmé) affiche une page « non trouvé »
  plutôt qu'une erreur brute.
