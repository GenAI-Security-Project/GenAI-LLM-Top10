#!/usr/bin/env python3
"""Local filesystem regression tests for safe Zenodo bundle replacement."""

import unittest
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import zenodo_release as z


class AtomicBundleTests(unittest.TestCase):
    def setUp(self):
        self.workspace = TemporaryDirectory()
        self.addCleanup(self.workspace.cleanup)
        self.root = Path(self.workspace.name)
        self.source = self.root / "source.md"
        self.source.write_text("new edition content", encoding="utf-8")
        self.missing = self.root / "missing.md"
        self.destination = self.root / "dist" / "release.zip"
        root_patch = patch.object(z, "REPO_ROOT", self.root)
        root_patch.start()
        self.addCleanup(root_patch.stop)

    def make_previous_bundle(self):
        self.destination.parent.mkdir(parents=True)
        with zipfile.ZipFile(self.destination, "w") as archive:
            archive.writestr("previous.md", "previous successful bundle")
        return self.destination.read_bytes()

    def test_failed_rebuild_preserves_previous_bundle(self):
        previous = self.make_previous_bundle()
        with self.assertRaises(FileNotFoundError):
            z.write_bundle([self.source, self.missing], self.destination)
        self.assertEqual(self.destination.read_bytes(), previous)
        self.assertEqual(list(self.destination.parent.iterdir()), [self.destination])

    def test_failed_first_build_leaves_no_archive(self):
        with self.assertRaises(FileNotFoundError):
            z.write_bundle([self.source, self.missing], self.destination)
        self.assertFalse(self.destination.exists())
        self.assertEqual(list(self.destination.parent.iterdir()), [])

    def test_failed_replacement_preserves_previous_bundle(self):
        previous = self.make_previous_bundle()
        with patch.object(Path, "replace", side_effect=OSError("replacement failed")):
            with self.assertRaisesRegex(OSError, "replacement failed"):
                z.write_bundle([self.source], self.destination)
        self.assertEqual(self.destination.read_bytes(), previous)
        self.assertEqual(list(self.destination.parent.iterdir()), [self.destination])

    def test_successful_first_build_creates_destination(self):
        self.assertEqual(z.write_bundle([self.source], self.destination), self.destination)
        with zipfile.ZipFile(self.destination) as archive:
            self.assertEqual(archive.read("source.md"), self.source.read_bytes())
        self.assertEqual(list(self.destination.parent.iterdir()), [self.destination])

    def test_successful_rebuild_replaces_previous_bundle(self):
        self.make_previous_bundle()
        result = z.write_bundle([self.source], self.destination)
        self.assertEqual(result, self.destination)
        with zipfile.ZipFile(self.destination) as archive:
            self.assertEqual(archive.namelist(), ["source.md"])
            self.assertEqual(archive.read("source.md"), self.source.read_bytes())
            self.assertIsNone(archive.testzip())
        self.assertEqual(list(self.destination.parent.iterdir()), [self.destination])


if __name__ == "__main__":
    unittest.main()
