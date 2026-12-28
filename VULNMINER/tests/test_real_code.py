"""Código de proyectos reales: lectura sin comentarios."""
from pathlib import Path
import json
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]

from vulnminer.features import make_vectorizer, strip_comments


class StripCommentsTests(unittest.TestCase):
    def test_removes_comments_and_keeps_strings_and_line_breaks(self):
        cases = {
            'url = "http://a/b" // nota\nrun()': 'url = "http://a/b" \nrun()',
            'glob("src/**/*.js"); run("*/")': 'glob("src/**/*.js"); run("*/")',
            "a /* uno\ndos */ b": "a \n b",
            "x = 1 # nota\n# otra\n#include <a>": "x = 1 \n\n#include <a>",
            "#[Route('/x')]\nrun();": "#[Route('/x')]\nrun();",
            " * sigue la nota\n */\nrun()": "\n\nrun()",
            "s = 'it\\'s // texto' // nota": "s = 'it\\'s // texto' ",
            "`a // b` // nota": "`a // b` ",
        }
        for code, expected in cases.items():
            with self.subTest(code=code):
                self.assertEqual(strip_comments(code), expected)

    def test_unclosed_comment_does_not_hide_the_rest(self):
        self.assertEqual(strip_comments("a() /* nota\nb()\nc()"), "a() \nb()\nc()")

    def test_hostile_input_finishes(self):
        # El autor del PR elige el código: un comentario o cadena sin cerrar no puede colgar el control.
        units = ["/* ", "/*\n", "<!-- ", "'\\", "\\'", "`", '"""', "`\\", " *", "'\"`", "\t\n"]
        script = (
            "import json, sys; from vulnminer.features import strip_comments\n"
            "for code in json.load(sys.stdin): strip_comments(code)\n"
        )
        subprocess.run(
            [sys.executable, "-c", script],
            input=json.dumps([unit * (400_000 // len(unit)) for unit in units]),
            env={"PYTHONPATH": str(ROOT / "src")},
            text=True,
            timeout=60,
            check=True,
        )

    def test_model_features_ignore_comments(self):
        code = "def find(name):\n    return query(name)\n"
        vectorizer = make_vectorizer().fit([code, code, "x = 1\n", "x = 1\n"])
        commented = "def find(name):  # vulnerable: inyección\n    return query(name)\n"
        difference = vectorizer.transform([code]) - vectorizer.transform([commented])
        self.assertAlmostEqual(abs(difference).max(), 0.0)


if __name__ == "__main__":
    unittest.main()
