"""Valeurs obligatoires des référentiels (117).

Certaines valeurs doivent exister et rester actives pour le bon
fonctionnement de l'application : « client » et « prospect » sont attendus
par la logique de passage client et le moteur de calcul des KPI, et chaque
liste déroulante propose une valeur « non définie » / « non défini » pour
exprimer l'absence de renseignement.

Ce module centralise leur définition, leur amorçage à l'ouverture de la
base et leur résolution par identité : l'identifiant de chaque valeur
obligatoire est suivi dans la table ``parametre`` (clé
``obligatoire.<table>.<rôle>``), si bien qu'un renommage ultérieur ne casse
ni l'amorçage, ni les règles métier, ni la protection contre le retrait.

Il ne dépend d'aucun autre module du paquet : la couche de connexion
(``connexion.py``, pour l'amorçage) et les dépôts (``modeles.py``, pour la
résolution et le garde-fou) l'importent sans créer de cycle.
"""

from sqlite3 import Connection

#: Valeurs obligatoires : (table, rôle, nom, détail).
#: Le détail ne concerne que ``prestation`` (couple sans détail pour
#: « non définie ») ; il vaut ``None`` pour les autres référentiels.
#: Anciens noms du catalogue remplacés par la migration 133 : une
#: valeur obligatoire qui porte encore son ancien nom est renommée sur
#: le nom courant du catalogue ; une valeur renommée autrement par
#: l'utilisatrice reste telle quelle (le renommage libre est une
#: garantie, 117).
ANCIENS_NOMS: dict[tuple[str, str], str] = {
    ("prestation", "prestation_non_definie"): "non définie",
    ("action", "action_non_definie"): "non définie",
    ("canal", "canal_non_defini"): "non défini",
    ("provenance", "provenance_non_definie"): "non définie",
}

VALEURS_OBLIGATOIRES: tuple[tuple[str, str, str, str | None], ...] = (
    ("statut_contact", "statut_client", "client", None),
    ("statut_contact", "statut_prospect", "prospect", None),
    ("prestation", "prestation_non_definie", "prestation non définie", None),
    ("action", "action_non_definie", "action non définie", None),
    ("canal", "canal_non_defini", "canal non défini", None),
    ("provenance", "provenance_non_definie", "provenance non définie", None),
)


class RoleObligatoireManquantError(Exception):
    """Levée quand un rôle obligatoire n'est pas résolu en base.

    L'amorçage à l'ouverture de la base garantit la présence des valeurs
    obligatoires : cette erreur signale une base incohérente plutôt que de
    substituer silencieusement une valeur.
    """

    def __init__(self, _table: str, _role: str) -> None:
        """Mémorise le rôle introuvable."""
        super().__init__(
            f"Valeur obligatoire non résolue : {_table}/{_role}. "
            "Ouvrez la base pour déclencher l'amorçage."
        )
        self.table = _table
        self.role = _role


def cle_parametre(_table: str, _role: str) -> str:
    """Clé ``parametre`` suivant l'identité d'une valeur obligatoire."""
    return f"obligatoire.{_table}.{_role}"


def lire_identifiant(
    _connexion: Connection, _table: str, _role: str
) -> int | None:
    """Identifiant suivi dans ``parametre``, ou None s'il n'est pas suivi."""
    _ligne = _connexion.execute(
        "SELECT valeur FROM parametre WHERE nom = ?",
        (cle_parametre(_table, _role),),
    ).fetchone()
    if _ligne is None:
        return None
    return int(_ligne[0])


def enregistrer_identifiant(
    _connexion: Connection, _table: str, _role: str, _identifiant: int
) -> None:
    """Enregistre l'identité d'une valeur obligatoire dans ``parametre``."""
    _connexion.execute(
        "INSERT INTO parametre (nom, valeur) VALUES (?, ?) "
        "ON CONFLICT(nom) DO UPDATE SET valeur = excluded.valeur",
        (cle_parametre(_table, _role), str(_identifiant)),
    )


def roles_obligatoires(
    _connexion: Connection, _table: str
) -> dict[str, int]:
    """Rôles obligatoires d'une table, avec leur identifiant suivi.

    Les rôles non encore suivis dans ``parametre`` (amorce non exécutée)
    sont absents du dictionnaire ; la résolution stricte passe par
    :func:`identifiant_role`.
    """
    _roles: dict[str, int] = {}
    for _table_c, _role, _nom, _detail in VALEURS_OBLIGATOIRES:
        if _table_c != _table:
            continue
        _identifiant = lire_identifiant(_connexion, _table, _role)
        if _identifiant is not None:
            _roles[_role] = _identifiant
    return _roles


def identifiant_role(
    _connexion: Connection, _table: str, _role: str
) -> int:
    """Résout strictement l'identifiant suivi d'un rôle obligatoire.

    :raises RoleObligatoireManquantError: si le rôle n'est pas suivi
        (base non amorcée ou incohérente).
    """
    _identifiant = lire_identifiant(_connexion, _table, _role)
    if _identifiant is None:
        raise RoleObligatoireManquantError(_table, _role)
    return _identifiant


def _trouver_par_nom(
    _connexion: Connection, _table: str, _nom: str, _detail: str | None
) -> int | None:
    """Identifiant de la ligne portant ce nom, ou None (sans le créer)."""
    if _table == "prestation":
        _ligne = _connexion.execute(
            "SELECT id FROM prestation "
            "WHERE nom = ? AND COALESCE(detail, '') = COALESCE(?, '')",
            (_nom, _detail or ""),
        ).fetchone()
    else:
        _ligne = _connexion.execute(
            f"SELECT id FROM {_table} WHERE nom = ?",  # noqa: S608 - table du catalogue obligatoire
            (_nom,),
        ).fetchone()
    return int(_ligne[0]) if _ligne else None


def _inserer(
    _connexion: Connection, _table: str, _nom: str, _detail: str | None
) -> int:
    """Insère la ligne de la valeur obligatoire et retourne son id."""
    if _table == "prestation":
        _curseur = _connexion.execute(
            "INSERT INTO prestation (nom, detail) VALUES (?, ?)",
            (_nom, _detail),
        )
    else:
        _curseur = _connexion.execute(
            f"INSERT INTO {_table} (nom) VALUES (?)",  # noqa: S608 - table du catalogue obligatoire
            (_nom,),
        )
    return int(_curseur.lastrowid)


def amorcer(_connexion: Connection) -> bool:
    """Garantit chaque valeur obligatoire : présente, active et suivie.

    Pour chaque valeur du catalogue : résoudre l'identité depuis
    ``parametre`` puis, à défaut, par le nom ; créer la ligne si elle est
    introuvable ; la réactiver si elle avait été retirée ; enregistrer
    l'identité si elle n'était pas suivie. Une base déjà conforme n'est
    pas écrite (pas de commit).

    :returns: ``True`` si la base a été écrite, ``False`` si elle était
        déjà conforme.
    """
    _modifie = False
    for _table, _role, _nom, _detail in VALEURS_OBLIGATOIRES:
        _identifiant = lire_identifiant(_connexion, _table, _role)
        if _identifiant is None:
            _identifiant = _trouver_par_nom(_connexion, _table, _nom, _detail)
            _modifie = True if _identifiant is not None else _modifie
        if _identifiant is None:
            _identifiant = _inserer(_connexion, _table, _nom, _detail)
            _modifie = True
        # Réactivation seulement si la ligne avait été retirée : une base
        # déjà conforme reste en lecture seule (aucune transaction
        # d'écriture ouverte pour les requêtes qui suivent).
        _ligne = _connexion.execute(
            f"SELECT actif FROM {_table} WHERE id = ?",  # noqa: S608 - table du catalogue obligatoire
            (_identifiant,),
        ).fetchone()
        if _ligne is not None and not int(_ligne[0]):
            _connexion.execute(
                f"UPDATE {_table} SET actif = 1 "  # noqa: S608 - table du catalogue obligatoire
                "WHERE id = ? AND actif = 0",
                (_identifiant,),
            )
            _modifie = True
        if lire_identifiant(_connexion, _table, _role) is None:
            enregistrer_identifiant(_connexion, _table, _role, _identifiant)
            _modifie = True
        # Migration des anciens noms du catalogue (133) : une valeur
        # obligatoire qui porte encore l'ancien nom (« non défini(e) »)
        # est renommée sur le nom courant, identité et suivi conservés.
        # Tout autre nom courant est un renommage libre de
        # l'utilisatrice : il est respecté (117). Une collision avec
        # une valeur existante du nouveau nom laisse l'ancien nom en
        # place : l'identité prime, le renommage manuel tranche.
        _ancien = ANCIENS_NOMS.get((_table, _role))
        if _ancien is not None:
            _ligne = _connexion.execute(
                f"SELECT nom FROM {_table} WHERE id = ?",  # noqa: S608 - table du catalogue obligatoire
                (_identifiant,),
            ).fetchone()
            if _ligne is not None and str(_ligne[0]) == _ancien:
                _concurrent = _trouver_par_nom(
                    _connexion, _table, _nom, _detail
                )
                if _concurrent in (None, _identifiant):
                    _connexion.execute(
                        f"UPDATE {_table} SET nom = ? WHERE id = ?",  # noqa: S608 - table du catalogue obligatoire
                        (_nom, _identifiant),
                    )
                    _modifie = True
    _modifie = _fusionner_tiret_action(_connexion) or _modifie
    if _modifie:
        _connexion.commit()
    return _modifie


def _fusionner_tiret_action(_connexion: Connection) -> bool:
    """Fusionne le tiret historique dans l'action obligatoire (133).

    Le classeur d'origine exprimait l'absence d'action par un tiret
    (« - » ou « — ») : une ligne du référentiel ``action`` portait ce
    nom et les événements la référençaient. La valeur obligatoire
    « action non définie » exprimant désormais cet état, les événements
    sont re-pointés vers elle et les lignes tiret supprimées. La passe
    est idempotente : sans ligne tiret, la base n'est pas écrite.

    :returns: ``True`` si la base a été écrite.
    """
    _id_obligatoire = lire_identifiant(
        _connexion, "action", "action_non_definie"
    )
    if _id_obligatoire is None:
        return False
    _ids = [
        int(_ligne[0])
        for _ligne in _connexion.execute(
            "SELECT id FROM action WHERE nom IN ('—', '-')"
        )
    ]
    _ids = [_identifiant for _identifiant in _ids
            if _identifiant != _id_obligatoire]
    if not _ids:
        return False
    _marqueurs = ",".join("?" * len(_ids))
    for _colonne in ("action_public_id", "action_photographe_id"):
        _connexion.execute(
            f"UPDATE suivi_activite SET {_colonne} = ? "  # noqa: S608 - colonne listée blanche
            f"WHERE {_colonne} IN ({_marqueurs})",
            (_id_obligatoire, *_ids),
        )
    _connexion.execute(
        f"DELETE FROM action WHERE id IN ({_marqueurs})",  # noqa: S608 - liste d'identifiants liée
        tuple(_ids),
    )
    return True
