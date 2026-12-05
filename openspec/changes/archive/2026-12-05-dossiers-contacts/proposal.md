# Proposal: Modélisation des contacts et des dossiers (D2)

## Why

La table `personne` ne comporte qu'un nom : deux contacts de la base n'ont d'ailleurs qu'un numéro de téléphone comme nom (`06 78 53 20 18`). Il est impossible de dédoublonner par téléphone, de relancer par email, ou de produire un annuaire des contacts.

Par ailleurs, le « parcours » d'une demande n'existe pas en tant que tel en base : les événements d'une même demande sont reliés à une personne, et le cycle doit être reconstruit a posteriori par proximité temporelle (cas de Justine Têtu : 2 cycles, 7 événements, mélangés dans une seule chronologie). Un identifiant de dossier explicite permettrait de tracer chaque demande de bout en bout et de calculer des statistiques par dossier (délai demande → confirmation, taux d'abandon après devis).

Enfin, le passage prospect → client n'est pas daté : on sait qu'une personne est « client » sur sa ligne de demande, mais pas quand elle l'est devenue, ce qui empêche de calculer un vrai taux de conversion dans le temps.

## What Changes

- **Nouveau** : colonnes `telephone` et `email` (nullable) sur la table `personne`, avec migration idempotente. `PersonneRepository` sait les lire/écrire. Le formulaire de saisie permet de les renseigner quand une personne est créée.
- **Nouveau** : table `dossier` (`id`, `personne_id`, `prestation_id` nullable, `date_ouverture`, `libelle` nullable) et colonne `dossier_id` (nullable) sur `suivi_activite`, avec migration idempotente. À la saisie d'une action « Demande » ou « Réservation », un dossier est créé automatiquement ; les événements suivants de la même personne y sont rattachés tant que le dossier est ouvert.
- **Nouveau** : colonne `date_passage_client` (nullable) sur `personne`, renseignée automatiquement la première fois qu'un événement de la personne porte le statut « client ».
- **Modifié** : `src/kpi/bdd/connexion.py` (schéma + migration), `src/kpi/bdd/modeles.py` (repositories), `src/kpi/web/routes.py` + `saisie.html` (saisie des coordonnées et du dossier), `src/kpi/suivi.py` (champs du modèle).
- **Modifié** : tests + spec delta `openspec/changes/dossiers-contacts/specs/contacts-dossiers.md`.

### Amendement (5 décembre 2026) — refonte de l'écran « Evénements » (R1-R7)

La refonte de l'écran « Evénements » recentre l'application sur le
**dossier** (le lien entre une personne, une prestation et un ensemble
d'événements) :

- **Nouveau** : le bouton « + Ajouter un événement » devient « + Dossier ».
  Formulaire composite en trois blocs — personne (nom, téléphone, email,
  statut), prestation (nom + détail, création guidée si inexistante), puis
  premier événement obligatoire (date du jour par défaut, action du contact
  « Demande » par défaut, canal, provenance, action photographe, canal de
  réponse, commentaire). À la validation, l'utilisateurice atterrit sur
  l'écran du dossier créé.
- **Nouveau** : état « Ghost » — fermeture **manuelle** (bouton dédié dans
  l'écran du dossier), complétée par deux signaux automatiques
  paramétrables par l'utilisateurice :
  - **surbrillance** des dossiers ouverts sans mouvement depuis plus de
    7 jours (`seuil_alerte_jours`, défaut 7), à l'exclusion des
    candidats au ghosting (signaux disjoints) ;
  - **badge « candidat au ghosting »** sur les dossiers ouverts sans
    mouvement depuis plus de 30 jours (`seuil_inactivite_jours`, défaut 30).
- **Nouveau** : **système d'alertes** — un bandeau sur l'écran
  « Evénements » affiche le décompte disjoint des dossiers sans
  mouvement (plus de 7 jours mais moins de 30) et des candidats au
  ghosting (plus de 30 jours), chacun ouvrant en un clic
  la liste filtrée correspondante.
- **Nouveau** : colonnes `fermeture_motif` (Confirmation / Refus / Ghost) et
  `fermeture_date` sur `dossier` (migration idempotente). L'ajout d'un
  événement à un dossier fermé le réouvre.
- **Modifié** : la liste des événements devient une **liste des dossiers**,
  groupée par date de dernier événement décroissante (date, ligne
  horizontale, cartes), au maximum 3 cartes par ligne, pagination de 5 dates
  distinctes par page. Chaque carte affiche : nom de la personne, statut de
  la personne, type et détail de la prestation, état du dossier (déduit des
  événements tant que le dossier est ouvert). Un clic ouvre l'écran du
  dossier avec ses événements (ajout / modification / suppression).
- **Modifié** : filtres — « Personne… », « Filtrer » et « Effacer les
  filtres » restent toujours visibles (R2-R4) ; les autres filtres sont
  masqués derrière un bouton « Filtres avancés » (R5-R6) qui révèle aussi
  des filtres complémentaires sur le reste des champs des personnes,
  prestations et événements.
- **Nouveau** : **rattachement rétroactif** — les événements orphelins
  (`dossier_id` NULL, données du classeur importé) sont rattachés à des
  dossiers reconstruits par personne et proximité temporelle,
  **automatiquement au démarrage de l'application** (rejeu idempotent
  des règles d'ouverture/rattachement ; l'utilisateurice n'a rien à
  lancer, un outil de diagnostic reste disponible pour un rapport sans
  écriture).

#### Hors périmètre de l'amendement

- Les KPI ne changent pas (ils ignorent les dossiers).
- Pas de colonne `statut` sur `personne` : le statut de la personne reste
  dérivé du dernier statut connu de ses événements ; le champ « statut » du
  formulaire « + Dossier » alimente le premier événement.
- Les règles R2-R4 (filtre Personne, bouton Filtrer, lien Effacer les
  filtres) sont inchangées.

### Hors périmètre

- Pas de montant / statistiques financières (volontairement reporté, voir décision du 30/11/2026).
- Pas de date de prestation (reporté avec l'aspect financier).
- Pas de suppression de `dossier_id` existant : la colonne est nullable, les bases anciennes continuent de fonctionner sans dossier.
- Le rattachement automatique au dossier ouvert reste modifiable manuellement (champ dossier dans le formulaire).
