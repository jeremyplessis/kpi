# Design

## Context

Le corpus des specs principales (15 capabilities, ~200 requirements)
est rédigé en français, sans mot-clé normatif reconnu par le
validateur strict, avec de nombreuses descriptions longues. Voir
`proposal.md` pour la motivation (garde-fou `--strict` inutilisable).

## Goals / Non-Goals

**Goals :**

- `openspec validate --specs --strict` passe à 15/15.
- Le **sens** de chaque requirement est strictement préservé : aucun
  comportement décrit ne change, aucun scénario n'est perdu.

**Non-Goals :**

- Aucune retraduction anglaise du corpus : la langue reste le
  français, seuls les mots-clés normatifs passent à la forme
  reconnue.
- Aucun ajout de comportement, aucun nettoyage de fond au-delà de la
  conformité (une incohérence de contenu éventuellement découverte
  sera signalée, pas corrigée ici).

## Decisions

### 1. Mot-clé normatif : MUST, DOIT disparaît

Le validateur exige « SHALL » ou « MUST » en toutes lettres : « DOIT »
n'est pas reconnu. Convention retenue : **MUST** systématiquement
(le SHALL anglo-saxon n'apporte rien de plus ici), inséré dans la
phrase française existante (« le système MUST garantir... »). Les
requirements purement factuels (« Le lanceur s'appuie sur uv ») sont
reformulés en une obligation (« Le lanceur MUST s'appuyer sur uv »).

### 2. Descriptions longues : une phrase, le détail en scénarios

Une description de requirement porte **une seule phrase d'unique
comportement** (< 500 caractères). Le contenu détaillé déplacé part
dans des scénarios WHEN/THEN dédiés (formes déjà répandues dans le
corpus) plutôt que dans de nouveaux requirements — un requirement
existant garde son identité, ses scénarios historiques et son nom,
sauf si son texte décrit plusieurs comportements nettement
distincts, auquel cas il est découpé et le découpage est documenté
dans le corps du commit.

### 3. Scénarios sans étapes : complétion minimale

Les scénarios de `lancement-application` (« Mise à jour du code
depuis le dépôt distant ») reçoivent une étape WHEN/GIVEN et une
étape THEN déduites de leur contenu existant — le texte actuel est
réparti dans ces étapes, rien n'est inventé.

### 4. Vérification à deux niveaux

Chaque spec retravaillée doit passer `openspec validate <spec>
--type spec --strict` **et** le corpus entier `openspec validate
--specs --strict` (15/15). Le compte des scénarios avant/après est
vérifié par spec (aucune perte) : `openspec show <spec> --json` par
comparaison des listes de scénarios.

## Risks / Trade-offs

- [Reformulation qui glisse du sens] → Mitigation : déplacement
  verbatim du texte dans les scénarios plutôt que réécriture ; relecture
  spec par spec ; compte des scénarios avant/après.
- [Découpage de requirements ambigus] → Mitigation : découpage
  réservé aux cas nets ; tout cas douteux reste un seul requirement
  avec description raccourcie + scénarios.
- [Corpus dérive du code] → hors périmètre : les specs décrivent le
  comportement actuel ; toute divergence constatée est signalée à
  l'utilisateurice sans correction silencieuse.
