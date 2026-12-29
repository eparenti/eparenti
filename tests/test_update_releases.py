from contextlib import redirect_stdout
from io import BytesIO, StringIO
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from scripts import update_releases as updater


def row(repo, state, more=""):
    return f"| [name](https://github.com/{repo})<br>*Tagline* | Problem | Solution | {state} | {more} |"


def released(repo, tag):
    return f"**[{tag} released](https://github.com/{repo}/releases/tag/{tag})**"


class ReleaseUpdateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.readme = Path(self.temp.name) / "README.md"
        self.api = {}
        fake = patch.object(updater, "get", side_effect=self.get)
        fake.start()
        self.addCleanup(fake.stop)
        output = redirect_stdout(StringIO())
        output.__enter__()
        self.addCleanup(output.__exit__, None, None, None)

    def get(self, path):
        value = self.api.get(path)
        if isinstance(value, Exception):
            raise value
        return value

    def release(self, repo, tag):
        self.api[repo] = {}
        self.api[f"{repo}/releases/latest"] = {"tag_name": tag}

    def run_on(self, *rows, **options):
        self.readme.write_text("\n".join(("Intro", *rows, "End", "")))
        result = updater.update(self.readme, **options)
        return result, self.readme.read_text().split("\n")[1:-2]

    def test_new_version_moves_release_and_document_links(self):
        self.release("o/a", "v0.2.0")
        self.api["o/a/contents/docs/start.md?ref=v0.2.0"] = {}
        old = row("o/a", released("o/a", "v0.1.0") + "<br>Open source", "[start](https://github.com/o/a/blob/v0.1.0/docs/start.md)")
        result, rows = self.run_on(old)
        self.assertEqual(result, (True, []))
        self.assertEqual(rows, [old.replace("v0.1.0", "v0.2.0")])
        self.assertEqual(updater.update(self.readme), (False, []))

    def test_first_release_is_added_before_the_state(self):
        self.release("o/a", "v1.0")
        result, rows = self.run_on(row("o/a", "**Active development**"))
        self.assertEqual(result, (True, []))
        self.assertEqual(rows, [row("o/a", released("o/a", "v1.0") + "<br>**Active development**")])

    def test_rows_without_a_release_or_repository_link_do_not_change(self):
        self.api["o/a"] = {}
        rows = [row("o/a", "Maintained"), "| **private**<br>*Tagline* | P | S | Private | |",
                "| [org](https://github.com/org)<br>*Tagline* | P | S | Active | |"]
        result, after = self.run_on(*rows)
        self.assertEqual(result, (False, []))
        self.assertEqual(after, rows)

    def test_one_failure_is_reported_and_other_rows_still_update(self):
        self.release("o/b", "v2.0.0")
        self.api["o/a/releases/latest"] = ValueError("could not reach GitHub")
        first = row("o/a", released("o/a", "v0.1.0"))
        (changed, problems), rows = self.run_on(first, row("o/b", released("o/b", "v1.0.0")))
        self.assertTrue(changed)
        self.assertEqual(problems, ["o/a: could not reach GitHub"])
        self.assertEqual(rows, [first, row("o/b", released("o/b", "v2.0.0"))])

    def test_problems_leave_the_row_unchanged(self):
        document = "[start](https://github.com/o/a/blob/v0.1.0/gone.md)"
        cases = {
            "visitors cannot open it": (lambda: None, row("o/a", "Maintained")),
            "GitHub lists no release": (lambda: self.api.update({"o/a": {}}), row("o/a", released("o/a", "v0.1.0"))),
            "gone.md does not exist in v0.2.0": (lambda: self.release("o/a", "v0.2.0"), row("o/a", released("o/a", "v0.1.0"), document)),
            "unexpected release tag": (lambda: self.release("o/a", "v1.0](https://example.com)"), row("o/a", "Maintained")),
            "five cells": (lambda: self.release("o/a", "v0.2.0"), row("o/a", "One | two")),
        }
        for message, (prepare, before) in cases.items():
            with self.subTest(message=message):
                self.api.clear()
                prepare()
                (changed, problems), rows = self.run_on(before)
                self.assertFalse(changed)
                self.assertEqual(len(problems), 1)
                self.assertIn(message, problems[0])
                self.assertEqual(rows, [before])

    def test_check_reports_without_writing(self):
        self.release("o/a", "v0.2.0")
        before = row("o/a", released("o/a", "v0.1.0"))
        result, rows = self.run_on(before, check=True)
        self.assertEqual(result, (True, []))
        self.assertEqual(rows, [before])

    def test_missing_rows_are_an_error(self):
        with self.assertRaisesRegex(ValueError, "no project rows"):
            self.run_on("No table here")


class RequestTests(unittest.TestCase):
    def setUp(self):
        sleep = patch.object(updater.time, "sleep")
        sleep.start()
        self.addCleanup(sleep.stop)

    def error(self, code):
        return HTTPError("https://api.github.com", code, "error", {}, BytesIO())

    def test_not_found_is_none(self):
        with patch.object(updater, "urlopen", side_effect=self.error(404)):
            self.assertIsNone(updater.get("o/a"))

    def test_connection_failures_are_retried(self):
        with patch.object(updater, "urlopen", side_effect=[URLError("down"), self.error(502), BytesIO(b'{"ok": true}')]):
            self.assertEqual(updater.get("o/a"), {"ok": True})

    def test_rate_limit_and_repeated_failures_are_errors(self):
        for effect, message, calls in ((self.error(403), "HTTP 403", 1), (URLError("down"), "could not reach", 3)):
            with self.subTest(message=message):
                with patch.object(updater, "urlopen", side_effect=effect) as request:
                    with self.assertRaisesRegex(ValueError, message):
                        updater.get("o/a")
                self.assertEqual(request.call_count, calls)


if __name__ == "__main__":
    unittest.main()
