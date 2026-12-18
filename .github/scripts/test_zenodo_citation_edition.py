#!/usr/bin/env python3
"""Offline regression tests for edition and citation metadata validation."""

from __future__ import annotations

import io
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

import zenodo_release as z


class CitationEditionTests(unittest.TestCase):
    def setUp(self):
        self.cff = {
            "title": "Example release",
            "version": "2026",
            "authors": [{"family-names": "Example", "given-names": "Author"}],
            "license": "CC-BY-SA-4.0",
            "preferred-citation": {"version": "2026"},
        }
        self.spec = {
            "concept_env": "TEST_CONCEPT",
            "bundle": {"name": "example-{edition}", "include": []},
        }
        self.config = {"deposits": {"top10": self.spec}}

    def test_matching_version_builds_metadata(self):
        metadata = z.build_metadata(self.cff, self.spec, "2026", None)
        self.assertEqual(metadata["version"], "2026")

    def test_numeric_version_and_optional_preferred_citation(self):
        self.cff["version"] = 2026
        del self.cff["preferred-citation"]
        with patch.object(z, "discover_editions", return_value=["2026"]), \
             patch.object(z, "collect_files", return_value=[Path("example.md")]), \
             redirect_stdout(io.StringIO()):
            self.assertEqual(z.check(self.config, self.cff), 0)

    def test_release_rejects_stale_citation_version(self):
        self.assert_release_rejected("--dry-run", "2027", "CITATION.cff.*version.*2026.*2027")

    def test_release_rejects_missing_citation_version(self):
        del self.cff["version"]
        self.assert_release_rejected("--dry-run", "2026", "CITATION.cff.*version")

    def test_release_rejects_stale_preferred_citation_version(self):
        self.cff["version"] = "2027"
        self.assert_release_rejected("--dry-run", "2027", "preferred-citation.version.*2026.*2027")

    def test_check_rejects_stale_citation_for_latest_edition(self):
        with patch.object(z, "discover_editions", return_value=["2026", "2027"]), \
             patch.object(z, "collect_files", return_value=[Path("example.md")]), \
             redirect_stderr(io.StringIO()) as errors, redirect_stdout(io.StringIO()):
            self.assertEqual(z.check(self.config, self.cff), 1)
        self.assertIn("2027", errors.getvalue())

    def test_check_accepts_latest_citation_with_historical_editions(self):
        self.cff["version"] = "2027"
        self.cff["preferred-citation"]["version"] = "2027"
        with patch.object(z, "discover_editions", return_value=["2026", "2027"]), \
             patch.object(z, "collect_files", return_value=[Path("example.md")]), \
             redirect_stdout(io.StringIO()):
            self.assertEqual(z.check(self.config, self.cff), 0)

    def test_check_honors_explicit_historical_edition(self):
        with patch.object(sys, "argv", ["zenodo_release.py", "--check", "--edition", "2026"]), \
             patch.object(z, "load_config", return_value=self.config), \
             patch.object(z, "load_citation", return_value=self.cff), \
             patch.object(z, "discover_editions", return_value=["2026", "2027"]), \
             patch.object(z, "collect_files", return_value=[Path("example.md")]), \
             redirect_stdout(io.StringIO()):
            with self.assertRaises(SystemExit) as exc:
                z.main()
            self.assertEqual(exc.exception.code, 0)

    def test_release_modes_reject_stale_citation_before_writing_bundle(self):
        for mode in ("--dry-run", "--publish"):
            with self.subTest(mode=mode):
                self.assert_release_rejected(mode, "2027", "CITATION.cff.*version")

    def assert_release_rejected(self, mode, edition, expected):
        with patch.object(sys, "argv", ["zenodo_release.py", "--edition", edition, mode]), \
             patch.object(z, "load_config", return_value=self.config), \
             patch.object(z, "load_citation", return_value=self.cff), \
             patch.object(z, "discover_editions", return_value=["2026", "2027"]), \
             patch.object(z, "collect_files", return_value=[]), \
             patch.object(z, "write_bundle") as write, \
             patch.object(z, "deposit") as deposit, redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(SystemExit, expected):
                z.main()
            write.assert_not_called()
            deposit.assert_not_called()


if __name__ == "__main__":
    unittest.main()
