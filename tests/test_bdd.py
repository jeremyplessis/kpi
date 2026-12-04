"""Tests de la couche d'accès aux données (base, référentiels, suivi, GA).

Les tests portent sur des données synthétiques anonymisées : aucune donnée
personne réelle n'est versionnée.
"""

import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from kpi.bdd.connexion import BaseDonnees  # noqa: E402 - chemin ajusté pour les tests
from kpi.bdd.modeles import (  # noqa: E402 - chemin ajusté pour les tests
    DossierRepository,
    GoogleAnalyticsRepository,
    PersonneRepository,
    ReferentielRepository,
    SuiviRepository,
    TelephoneUtiliseError,
    ValeurUtiliseeError,
)
from kpi.suivi import EvenementSuivi  # noqa: E402 - chemin ajusté pour les tests


class TestBaseDonnees(unittest.TestCase):
    """Tests de la création et de l'ouverture de la base."""

    def test_creation_schema(self) -> None:
        """Une base neuve contient toutes les tables attendues."""
        with tempfile.TemporaryDirectory() as _dossier:
            _base = BaseDonnees(Path(_dossier) / "test.sqlite3")
            try:
                _curseur = _base.connexion.execute(
                    "SELECT name FROM sqlite_master WHERE type = 'table'"
                )
                _tables = {_ligne["name"] for _ligne in _curseur.fetchall()}
            finally:
                _base.fermer()
        for _attendu in (
            "canal",
            "provenance",
            "statut_contact",
            "prestation",
            "detail_prestation",
            "action",
            "personne",
            "suivi_activite",
            "ga_visiteurs",
            "ga_canaux",
            "ga_requetes",
        ):
            self.assertIn(_attendu, _tables)

    def test_reouverture_sans_doublon(self) -> None:
        """Rouvrir une base existante ne duplique pas les données."""
        with tempfile.TemporaryDirectory() as _dossier:
            _chemin = Path(_dossier) / "test.sqlite3"
            _base = BaseDonnees(_chemin)
            try:
                _referentiels = ReferentielRepository(_base)
                _referentiels.obtenir_ou_creer("canal", "mail")
                _base.valider()
            finally:
                _base.fermer()
            _base = BaseDonnees(_chemin)
            try:
                _referentiels = ReferentielRepository(_base)
                self.assertEqual(_referentiels.lister("canal"), ["mail"])
            finally:
                _base.fermer()

    def test_migration_ordre_saisie(self) -> None:
        """Une base sans la colonne reçoit un ordre_saisie backfillé.

        Valeurs témoins : trois lignes insérées dans l'ordre id 1, 2, 3
        reçoivent ordre_saisie 1, 2, 3, et la migration est idempotente.
        """
        with tempfile.TemporaryDirectory() as _dossier:
            _chemin = Path(_dossier) / "test.sqlite3"
            _base = BaseDonnees(_chemin)
            _base.connexion.execute("DROP INDEX IF EXISTS idx_suivi_ordre")
            _base.connexion.execute(
                "ALTER TABLE suivi_activite DROP COLUMN ordre_saisie"
            )
            _pid = PersonneRepository(_base).obtenir_ou_creer("Alice Martin")
            for _jour in (5, 3, 9):
                _base.connexion.execute(
                    "INSERT INTO suivi_activite (date, personne_id) VALUES (?, ?)",
                    (f"2025-01-{_jour:02d}", _pid),
                )
            _base.valider()
            _base.fermer()

            def _lire_ordres() -> list[int]:
                _base_ouverte = BaseDonnees(_chemin)
                try:
                    return [
                        _ligne["ordre_saisie"]
                        for _ligne in _base_ouverte.connexion.execute(
                            "SELECT ordre_saisie FROM suivi_activite ORDER BY id"
                        ).fetchall()
                    ]
                finally:
                    _base_ouverte.fermer()

            self.assertEqual(_lire_ordres(), [1, 2, 3])
            # La migration est idempotente : réouverture sans changement.
            self.assertEqual(_lire_ordres(), [1, 2, 3])

    def test_index_colonnes_filtre_crees_et_idempotents(self) -> None:
        """Les 8 index de filtre sur suivi_activite sont présents et idempotents.

        Valeurs témoins : à l'ouverture d'une base neuve, PRAGMA index_list
        contient les 8 index ; une réouverture ne change rien.
        """
        with tempfile.TemporaryDirectory() as _dossier:
            _chemin = Path(_dossier) / "test.sqlite3"
            _base = BaseDonnees(_chemin)
            try:
                _noms = {
                    _ligne["name"]
                    for _ligne in _base.connexion.execute(
                        "PRAGMA index_list(suivi_activite)"
                    ).fetchall()
                }
            finally:
                _base.fermer()
            _attendus = {
                "idx_suivi_statut",
                "idx_suivi_prestation",
                "idx_suivi_detail",
                "idx_suivi_canal",
                "idx_suivi_canal2",
                "idx_suivi_provenance",
                "idx_suivi_action_public",
                "idx_suivi_action_photo",
            }
            self.assertTrue(_attendus.issubset(_noms))
            # Réouverture : idempotent, mêmes index.
            _base = BaseDonnees(_chemin)
            try:
                _noms2 = {
                    _ligne["name"]
                    for _ligne in _base.connexion.execute(
                        "PRAGMA index_list(suivi_activite)"
                    ).fetchall()
                }
            finally:
                _base.fermer()
            self.assertEqual(_noms, _noms2)


class TestReferentiels(unittest.TestCase):
    """Tests du dépôt des tables de référence."""

    def setUp(self) -> None:
        """Ouvre une base temporaire pour chaque test."""
        self._dossier = tempfile.TemporaryDirectory()
        self._base = BaseDonnees(Path(self._dossier.name) / "test.sqlite3")
        self._referentiels = ReferentielRepository(self._base)

    def tearDown(self) -> None:
        """Ferme la base et supprime le dossier temporaire."""
        self._base.fermer()
        self._dossier.cleanup()

    def test_table_inconnue_refusee(self) -> None:
        """Une table hors liste blanche lève une erreur (anti-injection)."""
        with self.assertRaises(ValueError):
            self._referentiels.lister("suivi_activite")
        with self.assertRaises(ValueError):
            self._referentiels.identifier("personne", "x")

    def test_obtenir_ou_creer(self) -> None:
        """La création est idempotente : même valeur, même identifiant."""
        _id1 = self._referentiels.obtenir_ou_creer("canal", "mail")
        _id2 = self._referentiels.obtenir_ou_creer("canal", "mail")
        self.assertEqual(_id1, _id2)
        self.assertEqual(self._referentiels.lister("canal"), ["mail"])

    def test_ajouter_existant_retourne_faux(self) -> None:
        """Ajouter une valeur déjà présente ne fait rien."""
        self.assertTrue(self._referentiels.ajouter("action", "Demande"))
        self.assertFalse(self._referentiels.ajouter("action", "Demande"))


class TestRetraitValeurUtilisee(unittest.TestCase):
    """Tests du retrait d'une valeur de liste (demande D75).

    Une valeur utilisée par au moins un événement ne peut pas être
    retirée : ``retirer`` lève ``ValeurUtiliseeError`` et la base reste
    inchangée.
    """

    def setUp(self) -> None:
        """Ouvre une base temporaire avec un événement canal « mail »."""
        self._dossier = tempfile.TemporaryDirectory()
        self._base = BaseDonnees(Path(self._dossier.name) / "test.sqlite3")
        self._referentiels = ReferentielRepository(self._base)
        self._suivi = SuiviRepository(self._base)
        self._suivi.ajouter(
            EvenementSuivi(
                date=date(2025, 1, 14),
                personne="Alice Martin",
                canal="mail",
                canal2="mail",
            )
        )
        self._base.valider()

    def tearDown(self) -> None:
        """Ferme la base et supprime le dossier temporaire."""
        self._base.fermer()
        self._dossier.cleanup()

    def test_compter_utilisation_sans_evenement(self) -> None:
        """Une valeur sans événement retourne 0."""
        self._referentiels.obtenir_ou_creer("canal", "instagram")
        self.assertEqual(
            self._referentiels.compter_utilisation("canal", "instagram"), 0
        )

    def test_compter_utilisation_deux_colonnes(self) -> None:
        """Les deux colonnes canal (canal_id et canal2_id) sont comptées."""
        self.assertEqual(
            self._referentiels.compter_utilisation("canal", "mail"), 2
        )

    def test_retrait_valeur_utilisee_leve_exception(self) -> None:
        """Retirer « mail » (utilisée) lève ValeurUtiliseeError."""
        with self.assertRaises(ValeurUtiliseeError) as _contexte:
            self._referentiels.retirer("canal", "mail")
        self.assertEqual(_contexte.exception.utilisations, 2)
        # La valeur est toujours active.
        self.assertIn("mail", self._referentiels.lister("canal"))

    def test_retrait_valeur_non_utilisee(self) -> None:
        """Retirer une valeur sans événement la désactive (actif = 0)."""
        self._referentiels.obtenir_ou_creer("canal", "tiktok")
        self.assertTrue(self._referentiels.retirer("canal", "tiktok"))
        self.assertNotIn("tiktok", self._referentiels.lister("canal"))

    def test_retrait_valeur_inconnue_retourne_faux(self) -> None:
        """Retirer une valeur absente retourne False sans exception."""
        self.assertFalse(self._referentiels.retirer("canal", "inconnu"))


class TestSuiviRepository(unittest.TestCase):
    """Tests du dépôt de la table de suivi."""

    def setUp(self) -> None:
        """Ouvre une base temporaire pour chaque test."""
        self._dossier = tempfile.TemporaryDirectory()
        self._base = BaseDonnees(Path(self._dossier.name) / "test.sqlite3")
        self._suivi = SuiviRepository(self._base)

    def tearDown(self) -> None:
        """Ferme la base et supprime le dossier temporaire."""
        self._base.fermer()
        self._dossier.cleanup()

    def test_ajout_puis_liste(self) -> None:
        """Un événement ajouté est restitué à l'identique."""
        _evenement = EvenementSuivi(
            date=date(2025, 1, 14),
            personne="Alice Martin",
            statut_contact="prospect",
            action_public="Demande",
            canal="formulaire de contact",
            prestation="Séances",
            detail_prestation="Famille",
            commentaire="Premier contact",
        )
        self._suivi.ajouter(_evenement)
        _lus = self._suivi.lister()
        self.assertEqual(len(_lus), 1)
        self.assertEqual(_lus[0].personne, "Alice Martin")
        self.assertEqual(_lus[0].canal, "formulaire de contact")
        self.assertEqual(_lus[0].commentaire, "Premier contact")
        self.assertEqual(_lus[0].annee, 2025)
        self.assertEqual(_lus[0].mois, 1)

    def test_valeur_inconnue_creee_automatiquement(self) -> None:
        """Une valeur absente des listes est créée, jamais rejetée."""
        self._suivi.ajouter(
            EvenementSuivi(
                date=date(2025, 2, 1),
                personne="Bob Dupont",
                action_public="Action libre saisie",
            )
        )
        self.assertIn("Action libre saisie", self._suivi.lister()[0].action_public or "")
        _referentiels = ReferentielRepository(self._base)
        self.assertIn("Action libre saisie", _referentiels.lister("action"))

    def test_personne_dedoublonnee(self) -> None:
        """Deux événements d'une même personne ne créent qu'une personne."""
        for _jour in (10, 20):
            self._suivi.ajouter(
                EvenementSuivi(date=date(2025, 3, _jour), personne="Chloé Bernard")
            )
        _personnes = PersonneRepository(self._base)
        self.assertEqual(_personnes.lister(), ["Chloé Bernard"])

    def test_ordre_saisie_incremente(self) -> None:
        """Chaque ajout reçoit MAX(ordre_saisie)+1 : 1, 2, 3."""
        _ids = [
            self._suivi.ajouter(
                EvenementSuivi(date=date(2025, 4, _jour), personne="Alice Martin")
            )
            for _jour in (1, 2, 3)
        ]
        _ordres = [self._suivi.obtenir(_id).ordre_saisie for _id in _ids]
        self.assertEqual(_ordres, [1, 2, 3])

    def test_ordre_saisie_non_reutilise_apres_suppression(self) -> None:
        """Après suppression, le prochain ordre_saisie continue la séquence."""
        _id1 = self._suivi.ajouter(
            EvenementSuivi(date=date(2025, 4, 1), personne="Alice Martin")
        )
        self._suivi.ajouter(
            EvenementSuivi(date=date(2025, 4, 2), personne="Bob Dupont")
        )
        self._suivi.supprimer(_id1)
        _id3 = self._suivi.ajouter(
            EvenementSuivi(date=date(2025, 4, 3), personne="Chloé Bernard")
        )
        self.assertEqual(self._suivi.obtenir(_id3).ordre_saisie, 3)

    def test_mettre_a_jour_conserve_ordre_saisie(self) -> None:
        """Modifier un événement ne change pas son rang de saisie."""
        _id = self._suivi.ajouter(
            EvenementSuivi(
                date=date(2025, 5, 1), personne="Alice Martin", commentaire="avant"
            )
        )
        self._suivi.mettre_a_jour(
            _id,
            EvenementSuivi(
                date=date(2025, 5, 2), personne="Alice Martin", commentaire="après"
            ),
        )
        _lu = self._suivi.obtenir(_id)
        self.assertEqual(_lu.ordre_saisie, 1)
        self.assertEqual(_lu.commentaire, "après")


class TestPersonneNormalisation(unittest.TestCase):
    """Tests de la normalisation des noms et de la détection de doublons."""

    def setUp(self) -> None:
        """Ouvre une base temporaire pour chaque test."""
        self._dossier = tempfile.TemporaryDirectory()
        self._base = BaseDonnees(Path(self._dossier.name) / "test.sqlite3")
        self._personnes = PersonneRepository(self._base)

    def tearDown(self) -> None:
        """Ferme la base et supprime le dossier temporaire."""
        self._base.fermer()
        self._dossier.cleanup()

    def test_normaliser_nom_casse_accents_espaces(self) -> None:
        """La normalisation ignore casse, accents et espaces.

        Valeurs témoins : « Justine Têtu », « justine têtu » et
        «JUSTINE  TETU» produisent tous « justinetetu ».
        """
        self.assertEqual(
            PersonneRepository.normaliser_nom("Justine Têtu"), "justinetetu"
        )
        self.assertEqual(
            PersonneRepository.normaliser_nom("justine têtu"), "justinetetu"
        )
        self.assertEqual(
            PersonneRepository.normaliser_nom("JUSTINE  TETU"), "justinetetu"
        )

    def test_trouver_par_nom_normalise(self) -> None:
        """Un nom saisi avec casse/accents différents retrouve la personne."""
        _id = self._personnes.obtenir_ou_creer("Justine Têtu")
        self._base.valider()
        self.assertEqual(
            self._personnes.trouver_par_nom_normalise("justine têtu"), _id
        )
        self.assertEqual(
            self._personnes.trouver_par_nom_normalise("JUSTINE TETU"), _id
        )
        self.assertIsNone(self._personnes.trouver_par_nom_normalise("inconnu"))

    def test_dernier_evenement_personne(self) -> None:
        """Le dernier événement d'une personne est le plus récent (date, ordre)."""
        _suivi = SuiviRepository(self._base)
        _pid = self._personnes.obtenir_ou_creer("Alice Martin")
        _suivi.ajouter(EvenementSuivi(
            date=date(2025, 1, 10), personne="Alice Martin",
            canal="mail", prestation="Mariage",
        ))
        _suivi.ajouter(EvenementSuivi(
            date=date(2025, 2, 5), personne="Alice Martin",
            canal="instagram", prestation="Séances",
        ))
        _suivi.ajouter(EvenementSuivi(
            date=date(2025, 1, 20), personne="Alice Martin",
            canal="téléphone",
        ))
        self._base.valider()
        _dernier = _suivi.dernier_evenement_personne(_pid)
        self.assertIsNotNone(_dernier)
        assert _dernier is not None
        self.assertEqual(_dernier.date, date(2025, 2, 5))
        self.assertEqual(_dernier.canal, "instagram")
        self.assertEqual(_dernier.prestation, "Séances")

    def test_dernier_evenement_personne_sans_evenement(self) -> None:
        """Une personne sans événement retourne None."""
        _suivi = SuiviRepository(self._base)
        _pid = self._personnes.obtenir_ou_creer("Nouvelle Personne")
        self._base.valider()
        self.assertIsNone(_suivi.dernier_evenement_personne(_pid))


class TestCoordonneesPersonne(unittest.TestCase):
    """Tests des coordonnées structurées de la personne (D2)."""

    def setUp(self) -> None:
        """Ouvre une base temporaire pour chaque test."""
        self._dossier = tempfile.TemporaryDirectory()
        self._base = BaseDonnees(Path(self._dossier.name) / "test.sqlite3")
        self._personnes = PersonneRepository(self._base)

    def tearDown(self) -> None:
        """Ferme la base et supprime le dossier temporaire."""
        self._base.fermer()
        self._dossier.cleanup()

    def test_creation_avec_coordonnees(self) -> None:
        """Une personne nouvelle est créée avec téléphone et email."""
        _id = self._personnes.obtenir_ou_creer(
            "Alice Martin", "06 12 34 56 78", "alice@exemple.fr"
        )
        _personne = self._personnes.obtenir(_id)
        assert _personne is not None
        self.assertEqual(_personne.nom, "Alice Martin")
        self.assertEqual(_personne.telephone, "06 12 34 56 78")
        self.assertEqual(_personne.email, "alice@exemple.fr")

    def test_personne_existante_non_modifiee(self) -> None:
        """Une personne existante garde ses coordonnées (création seule)."""
        _id = self._personnes.obtenir_ou_creer("Alice Martin")
        _id2 = self._personnes.obtenir_ou_creer(
            "Alice Martin", "06 12 34 56 78", "alice@exemple.fr"
        )
        self.assertEqual(_id, _id2)
        _personne = self._personnes.obtenir(_id)
        assert _personne is not None
        self.assertIsNone(_personne.telephone)
        self.assertIsNone(_personne.email)

    def test_doublon_telephone_refuse(self) -> None:
        """La création avec le téléphone d'une autre personne est refusée."""
        self._personnes.obtenir_ou_creer("Alice Martin", "06 12 34 56 78")
        with self.assertRaises(TelephoneUtiliseError):
            self._personnes.obtenir_ou_creer("Bob Dupont", "06 12 34 56 78")
        # La personne refusée n'est pas créée.
        self.assertIsNone(self._personnes.trouver_par_nom("Bob Dupont"))

    def test_definir_coordonnees(self) -> None:
        """La mise à jour explicite écrase les coordonnées existantes."""
        _id = self._personnes.obtenir_ou_creer(
            "Alice Martin", "06 11 11 11 11"
        )
        self._personnes.definir_coordonnees(
            _id, "06 22 22 22 22", "alice@ex.fr"
        )
        _personne = self._personnes.obtenir(_id)
        assert _personne is not None
        self.assertEqual(_personne.telephone, "06 22 22 22 22")
        self.assertEqual(_personne.email, "alice@ex.fr")

    def test_definir_coordonnees_refuse_doublon(self) -> None:
        """La mise à jour refuse le téléphone d'une autre personne."""
        self._personnes.obtenir_ou_creer("Alice Martin", "06 12 34 56 78")
        _id_bob = self._personnes.obtenir_ou_creer("Bob Dupont")
        with self.assertRaises(TelephoneUtiliseError):
            self._personnes.definir_coordonnees(
                _id_bob, "06 12 34 56 78", None
            )

    def test_migration_coordonnees_idempotente(self) -> None:
        """Une base sans les colonnes D2 les reçoit (NULL), sans doublon.

        Valeurs témoins : une personne et un événement existants sont
        conservés ; après réouverture, ``telephone``/``email``/
        ``date_passage_client`` existent et restent NULL.
        """
        _base = self._base
        _base.connexion.execute("DROP INDEX idx_personne_telephone")
        _base.connexion.execute("DROP INDEX idx_suivi_dossier")
        _base.connexion.execute("ALTER TABLE personne DROP COLUMN telephone")
        _base.connexion.execute("ALTER TABLE personne DROP COLUMN email")
        _base.connexion.execute(
            "ALTER TABLE personne DROP COLUMN date_passage_client"
        )
        _base.connexion.execute(
            "ALTER TABLE suivi_activite DROP COLUMN dossier_id"
        )
        _base.connexion.execute("DROP TABLE dossier")
        # Peuplement en SQL brut : les dépôts référencent les colonnes
        # qui viennent d'être retirées (c'est une base « ancienne »).
        _curseur = _base.connexion.execute(
            "INSERT INTO personne (nom) VALUES (?)", ("Alice Martin",)
        )
        _pid = int(_curseur.lastrowid)
        _base.connexion.execute(
            "INSERT INTO suivi_activite (date, personne_id) VALUES (?, ?)",
            ("2026-06-28", _pid),
        )
        _base.valider()
        _base.fermer()

        _base2 = BaseDonnees(Path(self._dossier.name) / "test.sqlite3")
        try:
            _personnes = PersonneRepository(_base2)
            _pid2 = _personnes.trouver_par_nom("Alice Martin")
            assert _pid2 is not None
            _personne = _personnes.obtenir(_pid2)
            assert _personne is not None
            self.assertIsNone(_personne.telephone)
            self.assertIsNone(_personne.email)
            self.assertIsNone(_personne.date_passage_client)
            _colonnes = {
                _ligne["name"]
                for _ligne in _base2.connexion.execute(
                    "PRAGMA table_info(suivi_activite)"
                ).fetchall()
            }
            self.assertIn("dossier_id", _colonnes)
            _tables = {
                _ligne["name"]
                for _ligne in _base2.connexion.execute(
                    "SELECT name FROM sqlite_master WHERE type = 'table'"
                ).fetchall()
            }
            self.assertIn("dossier", _tables)
        finally:
            _base2.fermer()

    def test_index_telephone_unique(self) -> None:
        """L'index unique partiel sur le téléphone est présent."""
        _noms = {
            _ligne["name"]
            for _ligne in self._base.connexion.execute(
                "PRAGMA index_list(personne)"
            ).fetchall()
        }
        self.assertIn("idx_personne_telephone", _noms)


class TestDossiers(unittest.TestCase):
    """Tests de la table dossier et du rattachement des événements (D2)."""

    def setUp(self) -> None:
        """Ouvre une base temporaire pour chaque test."""
        self._dossier_tmp = tempfile.TemporaryDirectory()
        self._base = BaseDonnees(Path(self._dossier_tmp.name) / "test.sqlite3")
        self._personnes = PersonneRepository(self._base)
        self._suivi = SuiviRepository(self._base)
        self._dossiers = DossierRepository(self._base)

    def tearDown(self) -> None:
        """Ferme la base et supprime le dossier temporaire."""
        self._base.fermer()
        self._dossier_tmp.cleanup()

    def _ajouter(
        self,
        _personne: str,
        _date: str = "2026-06-28",
        **_champs,
    ) -> int:
        """Enregistre un événement synthétique et retourne son identifiant."""
        return self._suivi.ajouter(
            EvenementSuivi(
                date=date.fromisoformat(_date),
                personne=_personne,
                **_champs,
            )
        )

    def test_ouverture_automatique_sur_demande(self) -> None:
        """Une Demande sans dossier précisé ouvre un dossier rattaché.

        Valeurs témoins : Demande « Mariage » le 2026-06-28 → dossier
        unique, date d'ouverture 2026-06-28, prestation Mariage.
        """
        _id = self._ajouter("Alice Martin", action_public="Demande",
                            prestation="Mariage")
        _pid = self._personnes.trouver_par_nom("Alice Martin")
        assert _pid is not None
        _liste = self._dossiers.lister_par_personne(_pid)
        self.assertEqual(len(_liste), 1)
        self.assertEqual(_liste[0].date_ouverture, "2026-06-28")
        self.assertEqual(_liste[0].prestation, "Mariage")
        _evenement = self._suivi.obtenir(_id)
        assert _evenement is not None
        self.assertEqual(_evenement.dossier_id, _liste[0].id)

    def test_ouverture_automatique_sur_reservation(self) -> None:
        """Une Réservation ouvre aussi un dossier."""
        self._ajouter("Alice Martin", action_public="Réservation")
        _pid = self._personnes.trouver_par_nom("Alice Martin")
        assert _pid is not None
        _ouvert = self._dossiers.ouvert_pour(_pid)
        assert _ouvert is not None
        self.assertEqual(_ouvert.date_ouverture, "2026-06-28")

    def test_rattachement_au_dossier_ouvert(self) -> None:
        """Un événement sans demande rejoint le dossier ouvert."""
        _id_demande = self._ajouter("Alice Martin", action_public="Demande")
        _id_devis = self._ajouter("Alice Martin", action_photographe="Devis")
        _demande = self._suivi.obtenir(_id_demande)
        _devis = self._suivi.obtenir(_id_devis)
        assert _demande is not None and _devis is not None
        self.assertEqual(_devis.dossier_id, _demande.dossier_id)

    def test_cloture_par_confirmation(self) -> None:
        """Une confirmation clôture : la demande suivante ouvre un dossier.

        Valeurs témoins : Demande → Confirmation → Demande produit deux
        dossiers, le troisième événement ouvre le second.
        """
        self._ajouter("Alice Martin", action_public="Demande")
        self._ajouter("Alice Martin", action_photographe="Confirmation")
        _id_nouvelle = self._ajouter("Alice Martin", action_public="Demande")
        _pid = self._personnes.trouver_par_nom("Alice Martin")
        assert _pid is not None
        self.assertEqual(len(self._dossiers.lister_par_personne(_pid)), 2)
        _evenement = self._suivi.obtenir(_id_nouvelle)
        assert _evenement is not None
        _ouvert = self._dossiers.ouvert_pour(_pid)
        assert _ouvert is not None
        self.assertEqual(_evenement.dossier_id, _ouvert.id)

    def test_cloture_par_refus(self) -> None:
        """Un refus public clôture aussi le dossier."""
        self._ajouter("Alice Martin", action_public="Demande")
        self._ajouter("Alice Martin", action_public="Refus")
        _pid = self._personnes.trouver_par_nom("Alice Martin")
        assert _pid is not None
        self.assertIsNone(self._dossiers.ouvert_pour(_pid))

    def test_sans_dossier_ouvert_reste_null(self) -> None:
        """Sans demande préalable, l'événement n'est rattaché à rien."""
        _id = self._ajouter("Alice Martin", action_photographe="Devis")
        _evenement = self._suivi.obtenir(_id)
        assert _evenement is not None
        self.assertIsNone(_evenement.dossier_id)

    def test_dossier_explicite_respecte(self) -> None:
        """Un dossier précisé dans l'événement est utilisé tel quel."""
        _pid = self._personnes.obtenir_ou_creer("Alice Martin")
        _id_dossier = self._dossiers.creer(_pid, "2026-06-28")
        _id = self._ajouter(
            "Alice Martin", action_public="Demande", dossier_id=_id_dossier
        )
        _evenement = self._suivi.obtenir(_id)
        assert _evenement is not None
        self.assertEqual(_evenement.dossier_id, _id_dossier)
        _pid_lu = self._personnes.trouver_par_nom("Alice Martin")
        assert _pid_lu is not None
        self.assertEqual(len(self._dossiers.lister_par_personne(_pid_lu)), 1)

    def test_evenement_sans_dossier_ouvert_apres_cloture(self) -> None:
        """Après clôture, un événement simple n'est rattaché à rien."""
        self._ajouter("Alice Martin", action_public="Demande")
        self._ajouter("Alice Martin", action_photographe="Confirmation")
        _id = self._ajouter("Alice Martin", action_photographe="Relance")
        _evenement = self._suivi.obtenir(_id)
        assert _evenement is not None
        self.assertIsNone(_evenement.dossier_id)

    def test_dossiers_independents_par_personne(self) -> None:
        """Le dossier ouvert d'une personne ne concerne pas l'autre."""
        self._ajouter("Alice Martin", action_public="Demande")
        _id_bob = self._ajouter("Bob Dupont", action_photographe="Devis")
        _bob = self._suivi.obtenir(_id_bob)
        assert _bob is not None
        self.assertIsNone(_bob.dossier_id)


class TestPassageClient(unittest.TestCase):
    """Tests de la date de passage client (D2)."""

    def setUp(self) -> None:
        """Ouvre une base temporaire pour chaque test."""
        self._dossier_tmp = tempfile.TemporaryDirectory()
        self._base = BaseDonnees(Path(self._dossier_tmp.name) / "test.sqlite3")
        self._personnes = PersonneRepository(self._base)
        self._suivi = SuiviRepository(self._base)

    def tearDown(self) -> None:
        """Ferme la base et supprime le dossier temporaire."""
        self._base.fermer()
        self._dossier_tmp.cleanup()

    def _lire_date_passage(self, _nom: str) -> str | None:
        """Retourne la date de passage client d'une personne."""
        _pid = self._personnes.trouver_par_nom(_nom)
        assert _pid is not None
        _personne = self._personnes.obtenir(_pid)
        assert _personne is not None
        return _personne.date_passage_client

    def test_premier_evenement_client_dated(self) -> None:
        """Le premier événement « client » date le passage.

        Valeurs témoins : événement client le 2026-06-28 → la personne
        porte date_passage_client = 2026-06-28.
        """
        self._suivi.ajouter(
            EvenementSuivi(
                date=date.fromisoformat("2026-06-28"),
                personne="Alice Martin",
                statut_contact="client",
            )
        )
        self.assertEqual(self._lire_date_passage("Alice Martin"), "2026-06-28")

    def test_evenement_client_ulterieur_non_écrasé(self) -> None:
        """Un événement client ultérieur ne change pas la date."""
        for _jour in ("2026-06-28", "2026-10-27"):
            self._suivi.ajouter(
                EvenementSuivi(
                    date=date.fromisoformat(_jour),
                    personne="Alice Martin",
                    statut_contact="client",
                )
            )
        self.assertEqual(self._lire_date_passage("Alice Martin"), "2026-06-28")

    def test_personne_jamais_cliente(self) -> None:
        """Sans événement « client », la date reste NULL."""
        self._suivi.ajouter(
            EvenementSuivi(
                date=date.fromisoformat("2026-06-28"),
                personne="Alice Martin",
                statut_contact="prospect",
            )
        )
        self.assertIsNone(self._lire_date_passage("Alice Martin"))

    def test_mise_a_jour_dated_elle_aussi(self) -> None:
        """Corriger un événement au statut client date le passage."""
        _id = self._suivi.ajouter(
            EvenementSuivi(
                date=date.fromisoformat("2026-06-28"),
                personne="Alice Martin",
                statut_contact="prospect",
            )
        )
        self._suivi.mettre_a_jour(
            _id,
            EvenementSuivi(
                date=date.fromisoformat("2026-07-01"),
                personne="Alice Martin",
                statut_contact="client",
            ),
        )
        self.assertEqual(self._lire_date_passage("Alice Martin"), "2026-07-01")


class TestGoogleAnalyticsRepository(unittest.TestCase):
    """Tests du dépôt des relevés Google Analytics."""

    def setUp(self) -> None:
        """Ouvre une base temporaire pour chaque test."""
        self._dossier = tempfile.TemporaryDirectory()
        self._base = BaseDonnees(Path(self._dossier.name) / "test.sqlite3")
        self._ga = GoogleAnalyticsRepository(self._base)

    def tearDown(self) -> None:
        """Ferme la base et supprime le dossier temporaire."""
        self._base.fermer()
        self._dossier.cleanup()

    def test_rechargement_mois_idempotent(self) -> None:
        """Recharger un mois remplace la valeur au lieu de la dupliquer."""
        self._ga.enregistrer_visiteurs(2025, 9, 877)
        self._ga.enregistrer_visiteurs(2025, 9, 900)  # correction du relevé
        self._base.connexion.commit()
        _releves = self._ga.lister_visiteurs()
        self.assertEqual(_releves, [(2025, 9, 900)])


if __name__ == "__main__":
    unittest.main()
