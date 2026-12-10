# Spec Delta

## MODIFIED Requirements

### Requirement: Filtres de la liste des dossiers (R2-R6)

Le champ « Personne… », le bouton « Filtrer » et le lien « Effacer les
filtres » conservent leur fonctionnalité et restent toujours visibles.
Les autres filtres sont masqués par défaut ; un bouton « Filtres avancés »
les révèle et ajoute des filtres complémentaires couvrant le reste des
champs des personnes (téléphone, email, statut — lus sur la personne), des
prestations (nom, détail — lus sur la prestation du dossier) et des
événements (action, canal, provenance, action photographe, canal de
réponse, commentaire, état du dossier). Les filtres s'appliquent
aux dossiers.

Une fois les filtres avancés dépliés, ils restent visibles après toute
action qui recharge la liste : « Filtrer », pagination, bandeau
d'alertes. L'état replié reste replié après « Filtrer » si la zone était
repliée. Enfin, la présence d'au moins un filtre avancé actif déploie la
zone, même sans le paramètre d'URL de dépliage : l'utilisateurice ne
perd jamais de vue les filtres qui produisent le résultat affiché.
Replier la zone (nouveau clic sur « Filtres avancés ») la masque et
efface toutes les valeurs saisies dans les filtres avancés : la liste
n'est plus filtrée par eux, seule la recherche « Personne » subsiste.

#### Scenario: Filtres de base visibles seuls

- **WHEN** la liste est affichée sans action
- **THEN** seuls « Personne… », « Filtrer » et « Effacer les filtres »
  sont visibles

#### Scenario: Filtres avancés révélés

- **WHEN** l'utilisateurice clique sur « Filtres avancés »
- **THEN** les filtres complémentaires apparaissent et le filtrage
  s'applique aux dossiers ; l'état déplié est conservé après « Filtrer »

#### Scenario: État déplié conservé par la recherche

- **WHEN** les filtres avancés sont dépliés et l'utilisateurice clique
  sur « Filtrer » (avec ou sans valeur saisie dans les filtres avancés)
- **THEN** la page rechargée affiche la zone des filtres avancés
  dépliée, avec les valeurs saisies conservées dans leurs champs

#### Scenario: État replié conservé par la recherche

- **WHEN** la zone des filtres avancés est repliée et l'utilisateurice
  clique sur « Filtrer »
- **THEN** la page rechargée affiche la zone repliée

#### Scenario: Replier masque la zone et efface les filtres avancés

- **WHEN** les filtres avancés sont dépliés, avec des valeurs saisies
  dans un ou plusieurs de leurs champs, et l'utilisateurice reclique
  sur « Filtres avancés » pour replier la zone
- **THEN** la page rechargée affiche la zone repliée, tous les champs
  de filtres avancés sont vides, et la liste n'est plus filtrée par
  ces valeurs (la recherche « Personne », elle, est conservée)

#### Scenario: Filtre avancé actif sans paramètre de dépliage

- **WHEN** l'URL de la liste contient au moins un filtre avancé actif
  (par exemple `filtre_statut=client`) sans paramètre de dépliage
- **THEN** la zone des filtres avancés est affichée dépliée, avec le
  filtre actif visible et sa valeur conservée dans son champ

#### Scenario: Filtres statut et détail lus sur le dossier

- **WHEN** l'utilisateurice filtre par statut « client » et par détail
  « Famille »
- **THEN** la liste ne garde que les dossiers dont la personne a le
  statut stocké « client » et dont la prestation du dossier porte le
  détail « Famille », quel que soit le statut ou le détail de leurs
  événements
