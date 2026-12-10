# Proposal

## Why

`openspec validate --specs --strict` échoue sur 11 des 15 specs du
projet : 127 avertissements de conformité (84 requirements sans
mot-clé normatif MUST/SHALL, 34 descriptions de plus de 500
caractères, 9 scénarios sans étape WHEN/GIVEN dans
`lancement-application`). Le mode strict — qui protège chaque
archivage de change — ne peut donc pas servir de garde-fou tant que
cette dette n'est pas résorbée.

## What Changes

- Chaque requirement du corpus porte un mot-clé normatif reconnu par
  le validateur (MUST ou SHALL), en français le cas échéant avec la
  formulation existante (« DOIT » devient « MUST ») : le sens ne
  change pas.
- Les descriptions de plus de 500 caractères sont raccourcies à une
  phrase d'unique comportement : les détails et exemples partent dans
  des scénarios dédiés ou des requirements séparés, sans changer le
  comportement décrit.
- Les 5 scénarios de « Mise à jour du code depuis le dépôt distant »
  (`lancement-application`) reçoivent leurs étapes WHEN/GIVEN et
  THEN.
- **Aucun changement de comportement du produit** : les specs
  décrivent le système tel qu'il est ; seule leur forme change.
  `openspec validate --specs --strict` passe à 15/15.

## Capabilities

### New Capabilities

(aucune)

### Modified Capabilities

(aucune — `skip_specs: true` : la conformité du corpus est un
raffinement de forme, sans changement de comportement observable)

## Impact

- `openspec/specs/*.md` : reformulation des requirements (11 specs,
  ~90 requirements touchés) ; aucun fichier de code, de test ou de
  documentation générée (les specs OpenSpec ne sont pas reprises dans
  le HTML).
- Répartition de la dette : contacts-dossiers (42), saisie-suivi (20),
  consultation-kpi (19), lanceur (11), charte-graphique (7),
  taux-conversion (6), lancement-application (6), filtres-kpi (6),
  ordre-saisie (4), valeurs-obligatoires (3), gestion-listes (3).
