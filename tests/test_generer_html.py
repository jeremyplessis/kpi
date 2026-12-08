"""Tests de la génération HTML de la documentation et du CHANGELOG (115).

Les tests construisent des sources synthétiques dans un dossier
temporaire : aucune documentation réelle n'est lue. Les valeurs
témoins (chemins des pages, liens réécrits) sont calculées à la main
et documentées dans les docstrings.
"""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from outils.generer_html import generer  # noqa: E402 - ajustement chemin

#: Miniature de volet : deux fichiers dans documentation/.
SOURCES = {
    "documentation/README.md": (
        "# 📚 Index\n\n"
        "Retour au [guide](utilisateur/guide.md) et au "
        "[volet technique](technique/).\n\n"
        "Voir [l'externe](https://exemple.fr/) aussi.\n"
    ),
    "documentation/technique/README.md": (
        "# 🛠️ Technique\n\n"
        "Retour à l'[index général](../README.md).\n\n"
        "```mermaid\nflow LR\n A --> B\n```\n"
    ),
    "documentation/utilisateur/guide.md": (
        "# ✍️ Guide\n\n"
        "Liste :\n\n"
        "- élément **gras** avec 🎨 émoji\n"
        "- `code` en ligne\n\n"
        "| Colonne | Valeur |\n|---|---|\n| A | 1 |\n\n"
        "```python\nprint('bonjour')\n```\n\n"
        "> Une citation.\n"
    ),
    "CHANGELOG.md": (
        "# 📜 CHANGELOG\n\n"
        "Consultez la [documentation](documentation/) et le "
        "[projet](README.md).\n"
    ),
    "README.md": (
        "# 📸 KPI\n\n"
        "Voir la [documentation](documentation/) du projet.\n"
    ),
}


class TestsGenerationHtml(unittest.TestCase):
    """Tests de la fonction generer sur des sources synthétiques."""

    def setUp(self) -> None:
        """Construit le dépôt synthétique et génère ses pages."""
        self._dossier = tempfile.TemporaryDirectory()
        self._racine = Path(self._dossier.name).resolve()
        for _chemin, _contenu in SOURCES.items():
            _fichier = self._racine / _chemin
            _fichier.parent.mkdir(parents=True, exist_ok=True)
            _fichier.write_text(_contenu, encoding="utf-8")
        # Bibliothèque embarquée simulée (vide suffit : seule sa
        # présence conditionne l'insertion des balises de rendu).
        _sortie = self._racine / "documentation" / "html"
        _sortie.mkdir(parents=True, exist_ok=True)
        (_sortie / "mermaid.min.js").write_text("", encoding="utf-8")
        generer(self._racine)

    def tearDown(self) -> None:
        """Supprime le dossier temporaire."""
        self._dossier.cleanup()

    def _html(self, _relatif: str) -> str:
        """Contenu d'une page générée, sans test d'existence préalable."""
        return (
            self._racine / "documentation" / "html" / _relatif
        ).read_text(encoding="utf-8")

    def test_couverture(self) -> None:
        """Chaque source couverte a sa page HTML en miroir.

        Témoin : 5 sources (projet, index, technique, guide, CHANGELOG)
        → accueil.html, README.html, technique/README.html,
        utilisateur/guide.html et changelog.html.
        """
        _pages = generer(self._racine)
        self.assertEqual(len(_pages), 5)
        for _relatif in (
            "accueil.html",
            "README.html",
            "technique/README.html",
            "utilisateur/guide.html",
            "changelog.html",
        ):
            self.assertTrue(
                (self._racine / "documentation" / "html" / _relatif).is_file(),
                f"page manquante : {_relatif}",
            )

    def test_rendu_markdown(self) -> None:
        """Titres, listes, tableaux, code, emphase et émojis sont rendus.

        Témoin : le guide produit <h1>, <ul>, <table>, <pre><code>,
        <strong>, <blockquote>, et l'émoji 🎨 est conservé ; le style
        est embarqué, sans ressource externe.
        """
        _page = self._html("utilisateur/guide.html")
        for _attendu in (
            "<h1>",
            "<ul>",
            "<table>",
            "<pre><code",
            "<strong>gras</strong>",
            "<blockquote>",
            "🎨",
            "<title>✍️ Guide</title>",
            "<style>",
        ):
            self.assertIn(_attendu, _page)
        self.assertNotIn("<link", _page)

    def test_liens_reecrits(self) -> None:
        """Les liens vers des sources couvertes deviennent des .html.

        Témoins : guide.md → guide.html ; ../README.md → ../README.html ;
        lien de dossier technique/ → technique/README.html ; dans le
        CHANGELOG, documentation/ → README.html et le README racine →
        accueil.html. L'URL externe reste inchangée.
        """
        _index = self._html("README.html")
        self.assertIn('href="utilisateur/guide.html"', _index)
        self.assertIn('href="technique/README.html"', _index)
        self.assertIn('href="https://exemple.fr/"', _index)
        _technique = self._html("technique/README.html")
        self.assertIn('href="../README.html"', _technique)
        _changelog = self._html("changelog.html")
        self.assertIn('href="README.html"', _changelog)
        self.assertIn('href="accueil.html"', _changelog)
        _accueil = self._html("accueil.html")
        self.assertIn('href="README.html"', _accueil)

    def test_determinisme(self) -> None:
        """Deux générations successives produisent les mêmes fichiers.

        Témoin : les octets de chaque page sont identiques (aucun
        horodatage injecté).
        """
        generer(self._racine)
        _premiere = {
            _page.relative_to(self._racine): _page.read_bytes()
            for _page in generer(self._racine)
        }
        for _page in generer(self._racine):
            self.assertEqual(
                _page.read_bytes(),
                _premiere[_page.relative_to(self._racine)],
                f"page non déterministe : {_page.name}",
            )

    def test_orphelins_supprimes(self) -> None:
        """Une page dont la source disparaît est supprimée.

        Témoin : guide.html existe après la première passe, disparaît
        après suppression de guide.md et régénération.
        """
        generer(self._racine)
        _page = self._racine / "documentation" / "html" / (
            "utilisateur/guide.html"
        )
        self.assertTrue(_page.is_file())
        (self._racine / "documentation" / "utilisateur" / "guide.md").unlink()
        generer(self._racine)
        self.assertFalse(_page.is_file())
        self.assertFalse(_page.parent.exists())

    def test_charte_graphique(self) -> None:
        """La page embarque la charte Cécile Plessis Photographe.

        Témoins : palette (beige #F4F2ED, sapin #353F38, vert foncé
        #475836, motif millimétré), titres Fraunces en repli serif,
        corps Red Hat Display en repli système, contenu dans une
        carte <main class="contenu"> ; les polices de la charte sont
        déclarées par @font-face vers le dossier local ``polices/``,
        avec un préfixe relatif correct selon la profondeur de la
        page ; aucune police chargée en ligne (aucune balise <link>).
        """
        _page = self._html("utilisateur/guide.html")
        for _attendu in (
            "--beige: #F4F2ED",
            "--sapin: #353F38",
            "--vert-fonce: #475836",
            "linear-gradient(90deg, rgba(135, 150, 117, .07) 1px",
            '"Fraunces", Georgia',
            '"Red Hat Display"',
            '<main class="contenu">',
            "@font-face",
            'url("../polices/fraunces-600.woff2")',
        ):
            self.assertIn(_attendu, _page)
        self.assertNotIn("<link", _page)
        _accueil = self._html("accueil.html")
        self.assertIn('url("polices/red-hat-display-400.woff2")', _accueil)
        self.assertNotIn("../polices", _accueil)

    def test_mermaid_rendu(self) -> None:
        """Les schémas mermaid deviennent des blocs à rendre par la lib.

        Témoins : le bloc du volet technique devient
        ``<pre class="mermaid">``, la page charge ``mermaid.min.js``
        par un chemin relatif correct et l'initialise ; une page sans
        schéma (le guide) ne charge pas la bibliothèque.
        """
        _technique = self._html("technique/README.html")
        self.assertIn('<pre class="mermaid">flow LR', _technique)
        self.assertIn('src="../mermaid.min.js"', _technique)
        self.assertIn("mermaid.initialize", _technique)
        _guide = self._html("utilisateur/guide.html")
        self.assertNotIn("mermaid.min.js", _guide)
        self.assertNotIn('class="mermaid"', _guide)

    def test_source_manquante(self) -> None:
        """Une source attendue absente arrête la génération.

        Témoins : sans CHANGELOG.md, puis sans dossier
        documentation/, generer lève FileNotFoundError sans écrire
        ni modifier aucune page.
        """
        generer(self._racine)
        _avant = sorted(
            _page.name for _page in self._racine.rglob("*.html")
        )
        (self._racine / "CHANGELOG.md").unlink()
        with self.assertRaises(FileNotFoundError):
            generer(self._racine)
        self.assertEqual(
            sorted(_page.name for _page in self._racine.rglob("*.html")),
            _avant,
            "des pages ont été écrites malgré l'erreur",
        )
        shutil.rmtree(self._racine / "documentation")
        (self._racine / "CHANGELOG.md").write_text("#", encoding="utf-8")
        with self.assertRaises(FileNotFoundError):
            generer(self._racine)
        self.assertFalse((self._racine / "documentation").exists())


if __name__ == "__main__":
    unittest.main()
