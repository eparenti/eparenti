from contextlib import redirect_stdout
from datetime import date
from io import StringIO
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import MagicMock, patch
from xml.etree import ElementTree

from scripts import update_contributions as updater


class ContributionUpdateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.readme = Path(self.temp.name) / "README.md"
        self.original = f"Profile introduction\n{updater.START}\nOld counts\n{updater.END}\nOther projects\n"
        self.readme.write_text(self.original)
        self.today = date(2026, 11, 17)
        self.environment = patch.dict(os.environ, {name: "test-token" for name in updater.ACCOUNTS.values()})
        self.environment.start()
        self.addCleanup(self.environment.stop)
        self.output = redirect_stdout(StringIO())
        self.output.__enter__()
        self.addCleanup(self.output.__exit__, None, None, None)
        self.counts = dict(zip(updater.FIELDS, (10, 3, 1, 2)), total=20)
        self.period = ("2025-11-16T00:00:00Z", "2026-11-17T23:59:59Z")
        self.result = (self.counts, self.period)

    def test_updates_all_counts_preserves_other_text_and_is_repeatable(self):
        with patch.object(updater, "fetch_counts", return_value=self.result):
            self.assertTrue(updater.update(self.readme, self.today))
            self.assertFalse(updater.update(self.readme, self.today))
        expected = (
            "<sub>Added up across my two GitHub accounts for the last year. "
            "Most of it is in private repositories. Counted 2026-11-17.</sub>"
        )
        self.assertEqual(self.readme.read_text(), self.original.replace("Old counts", expected))

    def add_panel(self):
        self.original = '<img src="img/activity.svg" alt="old counts" width="846">\n' + self.original
        self.readme.write_text(self.original)
        return self.readme.parent / "img" / "activity.svg"

    def test_panel_and_description_match_the_paragraph(self):
        panel = self.add_panel()
        with patch.object(updater, "fetch_counts", return_value=self.result):
            self.assertTrue(updater.update(self.readme, self.today))
        self.assertIn(
            'alt="40 contributions, 20 commits, 6 pull requests, 2 reviews, 4 issues" width="846"',
            self.readme.read_text(),
        )
        wide = [(40, 30), (200, 30), (360, 30), (520, 30), (680, 30)]
        narrow = [(24, 26), (218, 26), (24, 92), (218, 92), (24, 158)]
        for name, places, theme in (
            ("activity.svg", wide, "light"),
            ("activity-dark.svg", wide, "dark"),
            ("activity-small.svg", narrow, "light"),
            ("activity-small-dark.svg", narrow, "dark"),
        ):
            source = panel.with_name(name).read_text()
            labels = [node.text for node in ElementTree.fromstring(source).iter("{http://www.w3.org/2000/svg}text")]
            self.assertEqual(labels, list(updater.LABELS))
            for (x, y), number in zip(places, ("40", "20", "6", "2", "4")):
                self.assertIn(updater.pixel_text(x, y, number, updater.THEMES[theme][1]), source)

    def test_every_digit_can_be_drawn(self):
        drawings = {updater.pixel_text(0, 0, character, "#000") for character in "0123456789,"}
        self.assertEqual(len(drawings), 11)
        for source in updater.activity_images([1234567890, 0, 98, 7, 6]).values():
            ElementTree.fromstring(source)

    def test_panel_is_unchanged_by_preview_or_failure(self):
        panel = self.add_panel()
        with patch.object(updater, "fetch_counts", return_value=self.result):
            updater.update(self.readme, self.today, check=True)
        with patch.object(updater, "fetch_counts", side_effect=ValueError("API failed")):
            with self.assertRaisesRegex(ValueError, "API failed"):
                updater.update(self.readme, self.today)
        self.assertFalse(panel.exists())
        self.assertEqual(self.readme.read_text(), self.original)

    def test_second_account_failure_preserves_previous_paragraph(self):
        with patch.object(updater, "fetch_counts", side_effect=[self.result, ValueError("API failed")]):
            with self.assertRaisesRegex(ValueError, "API failed"):
                updater.update(self.readme, self.today)
        self.assertEqual(self.readme.read_text(), self.original)

    def test_preview_does_not_write(self):
        with patch.object(updater, "fetch_counts", return_value=self.result):
            self.assertTrue(updater.update(self.readme, self.today, check=True))
        self.assertEqual(self.readme.read_text(), self.original)

    def test_missing_token_stops_before_network(self):
        with patch.dict(os.environ, {"TEMPO_CONTRIBUTIONS_TOKEN": ""}):
            with patch.object(updater, "fetch_counts") as fetch:
                with self.assertRaisesRegex(ValueError, "Missing repository secrets"):
                    updater.update(self.readme, self.today)
                fetch.assert_not_called()
        self.assertEqual(self.readme.read_text(), self.original)

    def test_invalid_markers_preserve_file(self):
        for text in ("No markers", self.original + updater.START, updater.END + updater.START):
            with self.subTest(text=text):
                self.readme.write_text(text)
                with self.assertRaises(ValueError):
                    updater.update(self.readme, self.today)
                self.assertEqual(self.readme.read_text(), text)

    def test_different_calendar_periods_preserve_previous_paragraph(self):
        other_period = (self.period[0], "2026-11-18T23:59:59Z")
        with patch.object(updater, "fetch_counts", side_effect=[self.result, (self.counts, other_period)]):
            with self.assertRaisesRegex(ValueError, "different periods"):
                updater.update(self.readme, self.today)
        self.assertEqual(self.readme.read_text(), self.original)

    def response(self, payload, scopes="read:user"):
        response = MagicMock()
        response.__enter__.return_value = response
        response.headers.get.return_value = scopes
        response.read.return_value = json.dumps(payload).encode()
        return response

    def test_partial_graphql_error_is_rejected(self):
        with patch.object(updater, "urlopen", return_value=self.response({"data": {}, "errors": [{}]})):
            with self.assertRaisesRegex(ValueError, "query errors"):
                updater.fetch_counts("eparenti", "test-token")

    def test_wrong_account_is_rejected(self):
        payload = {"data": {"viewer": {"login": "tempo-64"}}}
        with patch.object(updater, "urlopen", return_value=self.response(payload)):
            with self.assertRaisesRegex(ValueError, "token must belong"):
                updater.fetch_counts("eparenti", "test-token")

    def test_missing_private_contribution_scope_is_rejected(self):
        with patch.object(updater, "urlopen", return_value=self.response({}, scopes="repo")):
            with self.assertRaisesRegex(ValueError, "read:user"):
                updater.fetch_counts("eparenti", "test-token")

    def test_missing_or_invalid_counts_are_rejected(self):
        collection = dict(zip(updater.FIELDS, (10, 3, 1, 2)))
        for total in (None, -1, True, "20", 15):
            with self.subTest(total=total):
                payload = {"data": {"viewer": {"login": "eparenti", "contributionsCollection": {
                    **collection, "contributionCalendar": {"totalContributions": total},
                    "startedAt": self.period[0], "endedAt": self.period[1]
                }}}}
                with patch.object(updater, "urlopen", return_value=self.response(payload)):
                    with self.assertRaises(ValueError):
                        updater.fetch_counts("eparenti", "test-token")


if __name__ == "__main__":
    unittest.main()
