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

### Hors périmètre

- Pas de montant / statistiques financières (volontairement reporté, voir décision du 30/11/2026).
- Pas de date de prestation (reporté avec l'aspect financier).
- Pas de suppression de `dossier_id` existant : la colonne est nullable, les bases anciennes continuent de fonctionner sans dossier.
- Le rattachement automatique au dossier ouvert reste modifiable manuellement (champ dossier dans le formulaire).
