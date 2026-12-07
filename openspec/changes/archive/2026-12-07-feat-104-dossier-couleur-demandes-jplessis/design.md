# Design

## Context

Le code couleur des dossiers (demande 92) est défini dans deux blocs
CSS de `src/kpi/web/gabarits/base.html` :

- `a.carte-dossier.carte-en-cours` (cartes de la liste, ~ligne 283) :
  liseré `#ABA857`, fond `#E8E6D0` ;
- `.entete-dossier.carte-en-cours` (en-tête de l'écran dossier,
  ~ligne 304) : liseré `#ABA857`.

Ces trois valeurs sont identiques à celles de `.badge-client`
(`border #ABA857`, `background #E8E6D0`). La palette de la charte est
déclarée en variables CSS `:root` : les nuances du vert (famille 04,
`--vert: #879675`) sont `#D0D3C5` (claire), `#ABB59D` (foncée) et
`#475836`. Les familles jaune (ghost/prospect), bleu (sans mouvement)
et beige/sapin (fermé) sont déjà affectées à d'autres statuts.

## Goals / Non-Goals

**Goals:**

- Donner au statut « en cours » des couleurs de la famille 04 vert,
  seule famille de la charte encore libre dans le code couleur, pour
  le distinguer de l'étiquette « client » (famille 03 vert clair,
  inchangée).

**Non-Goals:**

- Ne pas modifier les autres statuts (sans mouvement, candidat au
  ghosting, ghosté, fermé), l'étiquette « client » ou
  « prospect », ni les couleurs des graphiques KPI.
- Ne pas toucher aux routes, au schéma, aux calculs : aucun
  comportement fonctionnel ne change.

## Decisions

1. **Nuances retenues** : liseré `#ABB59D` (vert foncé de la famille
   04), fond `#D0D3C5` (vert clair de la famille 04). Ce sont les
   nuances documentées de `--vert` dans les variables `:root`.
   Alternative écartée : inverser (fond foncé, liseré clair) — le
   liseré doit rester plus foncé que le fond pour conserver la
   hiérarchie visuelle des autres statuts.
2. **Valeurs en dur, pas de nouvelle variable CSS** : les autres
   statuts utilisent des valeurs hexadécimales commentées, on garde
   la même convention (commentaires citant la nuance et la famille
   de la charte). Une variable `--statut-en-cours-*` n'apporterait
   rien, aucune réutilisation n'est prévue.
3. **Deux blocs modifiés** : la carte de liste et le liseré de
   l'en-tête dossier portent le même couple de valeurs, pour
   conserver la cohérence liste/écran exigée par le requirement
   « Cohérence du code couleur sur l'écran du dossier ».
4. **Tests** : `tests/test_web.py` vérifie les classes
   (`carte-en-cours`) mais pas les valeurs hexadécimales de ce
   statut ; aucun témoin de test ne devrait bouger. Un test
   existant (test_web.py:1691) vérifie la présence de couleurs de
   palette dans le CSS servi : `#D0D3C5` y figure déjà comme valeur
   attendue, la modification reste conforme.

## Risks / Trade-offs

- [Le fond `#D0D3C5` est proche du `--bord-clair` des bordures
  génériques] → Mitigation : c'est une nuance officielle de la
  charte, choisie avec l'utilisatrice ; le liseré `#ABB59D` et le
  texte plein maintiennent la lisibilité de la carte.
- [Contraste du texte sapin `#353F38` sur `#D0D3C5`] → ratio estimé
  ≈ 7:1, supérieur au seuil AA (4.5:1) : aucune dégradation
  d'accessibilité.
