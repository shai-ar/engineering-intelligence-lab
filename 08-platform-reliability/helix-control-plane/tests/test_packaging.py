# Copyright © 2026 Shailesh Arora. All rights reserved.
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from helix import cli
from scripts.package import archive, MODULES, ROOT


class Packaging(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual(set(MODULES), {p.stem for p in (ROOT / "helix").glob("*.py")})

    def test_paths(self):
        home = Path.home()
        with patch.dict(os.environ, {}, clear=True), patch.object(Path, "home", return_value=home):
            for platform, expected in (("win32", "AppData/Local"), ("darwin", "Library/Application Support"),
                                       ("linux", ".local/share"), ("freebsd14", ".local/share")):
                with patch("sys.platform", platform):
                    self.assertEqual(cli.data_directory(), home / expected / "HELIX")

    @unittest.skipUnless(os.name == "posix", "POSIX permissions")
    def test_private_data(self):
        with tempfile.TemporaryDirectory() as root, patch.dict(os.environ, {"XDG_DATA_HOME": root}, clear=True), patch("sys.platform", "linux"):
            path = Path(cli.local_database())
            self.assertEqual(path.parent.stat().st_mode & 0o777, 0o700)
            path.parent.chmod(0o755)
            with self.assertRaises(ValueError):
                cli.local_database()

    def test_archive_inventory(self):
        with tempfile.TemporaryDirectory() as root:
            a, b = [Path(root) / name for name in ("a.zip", "b.zip")]
            archive(a, {"b": b"2", "a": b"1"})
            archive(b, {"a": b"1", "b": b"2"})
            self.assertEqual(a.read_bytes(), b.read_bytes())
            with ZipFile(a) as z:
                self.assertEqual(z.namelist(), ["a", "b"])
            with self.assertRaises(FileExistsError):
                archive(a, {})
