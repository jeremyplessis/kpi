# Design

## Context

La liste des dossiers (`page_evenements`, gabarit
`evenements.html`) pilote la zone « Filtres avancés » par le paramètre
d'URL `filtres_avances=1` : la route le lit et le gabarit applique la
classe `cache` quand il est absent. Le script de la page n'ajoute le
champ caché `filtres_avances` au formulaire que lors du clic sur le
bouton « Filtres avancés » ; le bouton « Filtrer » soumet donc le
formulaire GET sans ce paramètre et la zone se replie.

Les filtres avancés possibles sont décrits par le tuple
`FILTRES_AVANCES` de `routes.py` (paires nom de champ → clé de carte).

## Goals / Non-Goals

**Goals :**

- L'état déplié survit au clic sur « Filtrer », pour une zone dépliée
  comme repliée.
- Robustesse sans JavaScript : un filtre avancé actif dans l'URL déploie
  la zone côté serveur.

**Non-Goals :**

- Conserver l'état déplié entre deux sessions ou par cookie.
- Modifier le fonctionnement des filtres eux-mêmes (champs, règles de
  correspondance) ni des liens du bandeau d'alertes (qui propagent déjà
  `filtres_avances=1`).
- Mémoriser l'état sur la page KPI, qui n'a pas de filtres avancés.

## Decisions

1. **Côté serveur en priorité** — `page_evenements` considère la zone
   dépliée si `filtres_avances=1` **ou** si au moins un champ du tuple
   `FILTRES_AVANCES` est non vide dans les paramètres d'URL. Les tests
   HTTP existants (sans JS) couvrent ainsi le comportement réel.
   Cette règle rend le repliage impossible tant qu'une valeur est
   active : le bouton « Filtres avancés » qui replie retire donc aussi
   du formulaire tous les champs de filtres avancés avant de
   soumettre — replier masque la zone **et** efface les valeurs.
   Alternative rejetée : ne corriger que le JavaScript ; l'état
   dépendrait de l'exécution du script et resterait fragile (URL
   partagée, favori, JS désactivé).

2. **Champ caché ajouté à la soumission par « Filtrer »** — le script de
   `evenements.html` ajoute un écouteur `submit` sur le formulaire :
   si la zone est dépliée, il ajoute le champ caché `filtres_avances=1`
   ; si elle est repliée, rien (le champ est retiré s'il existe, cas du
   formulaire réutilisé après un dépliage). Cela garde `filtres_avances`
   comme unique témoin de l'état dans l'URL.
   Alternative rejetée : un `<input type="hidden" name="filtres_avances">`
   statique dans le HTML — impossible de le faire commuter en replié
   sans JS, et il polluerait toutes les soumissions.

3. **Pas de nouveau paramètre d'URL** — on réutilise `filtres_avances=1`,
   déjà propagé par les liens d'alertes et la pagination ; aucune
   migration ni compatibilité à gérer.

## Risks / Trade-offs

- [Un filtre avancé rempli puis vidé garde la zone dépliée] → Comportement
  voulu : l'utilisateurice voit encore les filtres de sa recherche ;
  « Effacer les filtres » repart de zéro et le repliage de la zone
  efface toutes les valeurs des filtres avancés.
- [Soumission JS et champ caché en double (`filtres_avances=1&filtres_avances=1`)]
  → Le retrait du champ existant avant l'ajout dans l'écouteur `submit`
  évite le doublon ; côté serveur, seule la valeur `"1"` est testée.

## Migration Plan

Modification pure du gabarit et de la route, sans schéma ni donnée :
déploiement = redémarrage de l'application. Retour arrière = revert du
commit.
