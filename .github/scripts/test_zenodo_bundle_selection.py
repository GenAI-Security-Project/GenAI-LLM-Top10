#!/usr/bin/env python3
"""Offline regression tests for overlapping Zenodo bundle includes."""

import unittest
import warnings
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import zenodo_release as z


class BundleSelectionTests(unittest.TestCase):
    def setUp(self):
        self.workspace = TemporaryDirectory()
        self.addCleanup(self.workspace.cleanup)
        self.root = Path(self.workspace.name)
        self.final = self.root / "2026" / "final"
        self.nested = self.final / "nested"
        self.nested.mkdir(parents=True)
        self.entry = self.final / "entry.md"
        self.reference = self.nested / "reference.md"
        self.entry.write_text("entry", encoding="utf-8")
        self.reference.write_text("reference", encoding="utf-8")
        root_patch = patch.object(z, "REPO_ROOT", self.root)
        root_patch.start()
        self.addCleanup(root_patch.stop)

    def collect(self, includes, excludes=()):
        spec = {"bundle": {"include": includes, "exclude": excludes}}
        return z.collect_files(spec, "2026")

    def test_repeated_file_include_is_selected_once(self):
        files = self.collect(["{edition}/final/entry.md"] * 2)
        self.assertEqual(files, [self.entry])

    def test_overlapping_directories_and_explicit_files_are_unique(self):
        files = self.collect([
            "{edition}/final/nested", "{edition}/final", "{edition}/final/entry.md",
        ])
        self.assertEqual(files, [self.reference, self.entry])

    def test_exclusions_apply_to_overlapping_includes(self):
        files = self.collect(
            ["{edition}/final", "{edition}/final/nested"],
            ["*/nested/*"],
        )
        self.assertEqual(files, [self.entry])

    def test_bundle_contains_one_member_per_selected_file(self):
        files = self.collect(["{edition}/final", "{edition}/final/entry.md"])
        destination = self.root / "release.zip"
        with warnings.catch_warnings():
            warnings.simplefilter("error", UserWarning)
            z.write_bundle(files, destination)
        with zipfile.ZipFile(destination) as archive:
            self.assertEqual(archive.namelist(), [
                "2026/final/entry.md", "2026/final/nested/reference.md",
            ])
            self.assertIsNone(archive.testzip())


if __name__ == "__main__":
    unittest.main()
