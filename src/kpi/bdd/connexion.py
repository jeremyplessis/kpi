"""Ouverture et initialisation de la base SQLite de l'application.

La base est un simple fichier unique (par défaut ``kpi.sqlite3``) situé à côté
de l'application : la sauvegarde de l'outil se réduit donc à la copie de ce
fichier. Voir ``documentation/technique/architecture.md`` pour
le modèle de données complet.
"""

import sqlite3
from pathlib import Path

#: Schéma de la base : tables de référence, table principale et relevés GA.
SCHEMA = """
CREATE TABLE IF NOT EXISTS canal (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL UNIQUE,
    actif INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS provenance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL UNIQUE,
    actif INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS statut_contact (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL UNIQUE,
    actif INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS prestation (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL UNIQUE,
    actif INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS detail_prestation (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL UNIQUE,
    actif INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS action (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL UNIQUE,
    actif INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS personne (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    telephone TEXT,
    email TEXT,
    date_passage_client TEXT,
    actif INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS dossier (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    personne_id INTEGER NOT NULL REFERENCES personne(id),
    prestation_id INTEGER REFERENCES prestation(id),
    date_ouverture TEXT NOT NULL,
    libelle TEXT,
    fermeture_motif TEXT,
    fermeture_date TEXT
);
CREATE INDEX IF NOT EXISTS idx_dossier_personne ON dossier(personne_id);

CREATE TABLE IF NOT EXISTS parametre (
    nom TEXT PRIMARY KEY,
    valeur TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS suivi_activite (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    ordre_saisie INTEGER NOT NULL DEFAULT 0,
    personne_id INTEGER NOT NULL REFERENCES personne(id),
    statut_contact_id INTEGER REFERENCES statut_contact(id),
    action_public_id INTEGER REFERENCES action(id),
    canal_id INTEGER REFERENCES canal(id),
    provenance_id INTEGER REFERENCES provenance(id),
    prestation_id INTEGER REFERENCES prestation(id),
    detail_prestation_id INTEGER REFERENCES detail_prestation(id),
    action_photographe_id INTEGER REFERENCES action(id),
    canal2_id INTEGER REFERENCES canal(id),
    dossier_id INTEGER REFERENCES dossier(id),
    commentaire TEXT
);
CREATE INDEX IF NOT EXISTS idx_suivi_date ON suivi_activite(date);
CREATE INDEX IF NOT EXISTS idx_suivi_personne ON suivi_activite(personne_id);
CREATE INDEX IF NOT EXISTS idx_suivi_statut ON suivi_activite(statut_contact_id);
CREATE INDEX IF NOT EXISTS idx_suivi_prestation ON suivi_activite(prestation_id);
CREATE INDEX IF NOT EXISTS idx_suivi_detail ON suivi_activite(detail_prestation_id);
CREATE INDEX IF NOT EXISTS idx_suivi_canal ON suivi_activite(canal_id);
CREATE INDEX IF NOT EXISTS idx_suivi_canal2 ON suivi_activite(canal2_id);
CREATE INDEX IF NOT EXISTS idx_suivi_provenance ON suivi_activite(provenance_id);
CREATE INDEX IF NOT EXISTS idx_suivi_action_public ON suivi_activite(action_public_id);
CREATE INDEX IF NOT EXISTS idx_suivi_action_photo ON suivi_activite(action_photographe_id);

CREATE TABLE IF NOT EXISTS ga_visiteurs (
    annee INTEGER NOT NULL,
    mois INTEGER NOT NULL,
    visiteurs INTEGER NOT NULL,
    origine TEXT NOT NULL DEFAULT 'manuel',
    date_maj TEXT NOT NULL,
    PRIMARY KEY (annee, mois)
);

CREATE TABLE IF NOT EXISTS ga_canaux (
    annee INTEGER NOT NULL,
    mois INTEGER NOT NULL,
    canal TEXT NOT NULL,
    visiteurs INTEGER NOT NULL,
    origine TEXT NOT NULL DEFAULT 'manuel',
    date_maj TEXT NOT NULL,
    PRIMARY KEY (annee, mois, canal)
);

CREATE TABLE IF NOT EXISTS ga_requetes (
    annee INTEGER NOT NULL,
    mois INTEGER NOT NULL,
    requete TEXT NOT NULL,
    occurrences INTEGER NOT NULL,
    origine TEXT NOT NULL DEFAULT 'manuel',
    date_maj TEXT NOT NULL,
    PRIMARY KEY (annee, mois, requete)
);
"""


class BaseDonnees:
    """Gestion de la connexion à la base SQLite de l'application.

    :param _chemin: chemin du fichier de base (créé s'il n'existe pas).
    """

    def __init__(self, _chemin: str | Path = "kpi.sqlite3") -> None:
        """Ouvre la base, active les clés étrangères et crée le schéma."""
        self.chemin = Path(_chemin)
        self.connexion = sqlite3.connect(self.chemin)
        self.connexion.row_factory = sqlite3.Row
        self.connexion.execute("PRAGMA foreign_keys = ON")
        self._creer_schema()
        self._migrer_schema()

    def _creer_schema(self) -> None:
        """Crée les tables et index s'ils n'existent pas encore."""
        self.connexion.executescript(SCHEMA)
        self.connexion.commit()

    def _migrer_schema(self) -> None:
        """Applique les migrations idempotentes sur une base existante.

        Ajoute la colonne ``ordre_saisie`` si elle manque, puis la renseigne
        par ordre croissant de ``id`` (qui reflète l'ordre d'insertion).
        Ajoute ensuite les colonnes de la demande D2 (coordonnées des
        personnes, passage client, dossiers) si elles manquent, ainsi que
        les index associés (la colonne doit exister avant l'index), puis
        les colonnes de fermeture de l'amendement R1-R7.
        """
        _colonnes = {
            _ligne["name"]
            for _ligne in self.connexion.execute(
                "PRAGMA table_info(suivi_activite)"
            ).fetchall()
        }
        if "ordre_saisie" not in _colonnes:
            self.connexion.execute(
                "ALTER TABLE suivi_activite "
                "ADD COLUMN ordre_saisie INTEGER NOT NULL DEFAULT 0"
            )
            self.connexion.execute(
                """
                UPDATE suivi_activite
                SET ordre_saisie = (
                    SELECT COUNT(*)
                    FROM suivi_activite s2
                    WHERE s2.id <= suivi_activite.id
                )
                """
            )
            self.connexion.commit()
        self.connexion.execute(
            "CREATE INDEX IF NOT EXISTS idx_suivi_ordre "
            "ON suivi_activite(ordre_saisie)"
        )
        # --- D2 : contacts et dossiers (colonnes puis index) ---
        self._ajouter_colonne_si_absente("personne", "telephone", "TEXT")
        self._ajouter_colonne_si_absente("personne", "email", "TEXT")
        self._ajouter_colonne_si_absente(
            "personne", "date_passage_client", "TEXT"
        )
        self._ajouter_colonne_si_absente(
            "suivi_activite", "dossier_id", "INTEGER REFERENCES dossier(id)"
        )
        self.connexion.execute(
            "CREATE INDEX IF NOT EXISTS idx_suivi_dossier "
            "ON suivi_activite(dossier_id)"
        )
        self.connexion.execute(
            "CREATE UNIQUE INDEX IF NOT EXISTS idx_personne_telephone "
            "ON personne(telephone) "
            "WHERE telephone IS NOT NULL AND telephone != ''"
        )
        # --- Amendement R1-R7 : fermeture explicite des dossiers ---
        self._ajouter_colonne_si_absente(
            "dossier", "fermeture_motif", "TEXT"
        )
        self._ajouter_colonne_si_absente(
            "dossier", "fermeture_date", "TEXT"
        )
        self.connexion.commit()

    def _ajouter_colonne_si_absente(
        self, _table: str, _colonne: str, _definition: str
    ) -> None:
        """Ajoute une colonne à une table si elle n'existe pas encore.

        :param _table: nom de la table (littéral interne, jamais saisi).
        :param _colonne: nom de la colonne à ajouter.
        :param _definition: type et contraintes de la colonne.
        """
        _colonnes = {
            _ligne["name"]
            for _ligne in self.connexion.execute(
                f"PRAGMA table_info({_table})"
            ).fetchall()
        }
        if _colonne not in _colonnes:
            self.connexion.execute(
                f"ALTER TABLE {_table} ADD COLUMN {_colonne} {_definition}"
            )

    def valider(self) -> None:
        """Valide durablement les modifications en cours (COMMIT).

        À appeler explicitement après une écriture : la validation ne se
        fait plus implicitement à la fermeture, afin qu'un incident ne
        laisse jamais persister une écriture partielle.
        """
        self.connexion.commit()

    def annuler(self) -> None:
        """Annule les modifications en cours (ROLLBACK)."""
        self.connexion.rollback()

    def fermer(self) -> None:
        """Ferme la connexion sans valider.

        Les modifications non validées par :meth:`valider` sont perdues :
        c'est le comportement voulu pour ne jamais persister un état
        incohérent par accident.
        """
        self.connexion.close()
