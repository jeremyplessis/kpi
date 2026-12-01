# Proposal: Interdire le retrait d'une valeur de liste utilisée (D75)

## Why

Aujourd'hui, la page « Listes » (`/listes`) permet de retirer n'importe quelle
valeur d'une liste déroulante, même si des événements du suivi l'utilisent :
le retrait est accepté et un simple message informatif signale que N
événements conservent la valeur. Une valeur encore référencée peut donc
sortir des listes proposées à la saisie, ce qui fragilise la cohérence des
données (la saisie web refuse déjà les valeurs inactives pour `action`,
voir spec `saisie-suivi`).

La demande D75 exige l'inverse : **il ne doit pas être possible de retirer
une valeur tant qu'elle est utilisée au moins une fois**.

## What Changes

- **Modifié** : la route `POST /listes/retirer` refuse le retrait quand
  `ReferentielRepository.compter_utilisation()` retourne un nombre > 0.
  Aucun changement n'est écrit en base ; l'utilisatrice est redirigée vers
  `/listes` avec un message d'erreur explicite indiquant le nombre
  d'événements concernés.
- **Modifié** : `ReferentielRepository.retirer()` lève une exception
  `ValeurUtiliseeError` si la valeur est utilisée (garde-fou : aucune couche
  de l'application ne peut retirer une valeur référencée, même hors web).
- **Modifié** : le template `listes.html` désactive le bouton « Retirer »
  d'une valeur utilisée (`disabled` + `title` explicatif), met à jour le
  texte d'aide de la page, et affiche les refus dans un bandeau
  `bandeau-erreur` (et non plus `bandeau-succes`).
- **Modifié** : tests web existants (`test_retrait_de_valeur_utilisee`,
  `test_rajout_reactive_une_valeur_retiree`) + nouveaux tests unitaires
  (route et repository) couvrant le refus et le cas limite (valeur non
  utilisée : le retrait fonctionne toujours).

### Hors périmètre

- Pas de « suppression physique » (`DELETE`) : le mécanisme existant de
  désactivation (`actif = 0`) est conservé pour les valeurs non utilisées.
- Pas de changement sur le renommage (`/listes/renommer`), qui reste autorisé
  même pour une valeur utilisée.
- Pas de changement de schéma SQL.
