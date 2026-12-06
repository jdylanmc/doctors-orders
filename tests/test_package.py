from io import BytesIO
from pathlib import Path
import unittest
from zipfile import ZipFile

from scripts.package import build_archive

ROOT = Path(__file__).resolve().parents[1]


class PackageTests(unittest.TestCase):
    def test_reproducible_archive_contains_only_installable_runtime(self):
        first = build_archive()
        self.assertEqual(first, build_archive())
        with ZipFile(BytesIO(first)) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(
                set(archive.namelist()),
                {"DoctorsOrders/DoctorsOrders.toc", "DoctorsOrders/DoctorsOrders.lua"},
            )
            for name in archive.namelist():
                self.assertEqual(archive.read(name), (ROOT / name).read_bytes())
            toc = archive.read("DoctorsOrders/DoctorsOrders.toc").decode()
            for line in toc.splitlines():
                if line.strip() and not line.startswith("#"):
                    self.assertIn("DoctorsOrders/" + line, archive.namelist())
            self.assertIn("## AllowLoadGameType: forever", toc)
            self.assertIn("## ExcludeLoadGameType: standard, classic", toc)


if __name__ == "__main__":
    unittest.main()
