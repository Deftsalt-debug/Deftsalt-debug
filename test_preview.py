from pathlib import Path
import unittest
from preview import render

PROFILE = Path("README.md").read_text(encoding="utf-8")


class ProfileTests(unittest.TestCase):
    def test_live_profile(self) -> None:
        html = render(PROFILE)
        self.assertIn("<h1>Krishnendu Purohit</h1>", html)
        self.assertEqual(html.count("<a href="), 7)

    def test_project_names_are_separate_headings(self) -> None:
        # A single newline inside a paragraph collapses to a space on GitHub.
        html = render(PROFILE)
        self.assertEqual(html.count("<h3><a href="), 4)
        self.assertEqual(html.count("</a></h3>\n<p>"), 4)
        self.assertIn("<h2>Contact</h2>", html)

    def test_wrong_owner_and_missing_contact(self) -> None:
        for field in ["Deftsalt-debug/", "mailto:"]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                render(PROFILE.replace(field, "other/"))

    def test_examples_are_not_links(self) -> None:
        with self.assertRaises(ValueError):
            render(
                PROFILE.replace(
                    "[LinkedIn](https://linkedin.com/in/krishpurohit)",
                    "`[LinkedIn](https://linkedin.com/in/krishpurohit)`",
                )
            )

    def test_avoids_remote_assets_and_inline_scripts(self) -> None:
        with self.assertRaises(ValueError):
            render(PROFILE + "\n![pixel](https://example.org/p.png)")
        self.assertNotIn("<script>", render(PROFILE + "\n<script>1</script>"))
