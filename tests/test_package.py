from io import BytesIO
from pathlib import Path
import unittest
from zipfile import ZipFile

from scripts.package import build_archive

ROOT = Path(__file__).resolve().parents[1]


class PackageTests(unittest.TestCase):
    def test_reproducible_archive_contains_only_collection_manifest(self):
        first = build_archive()
        self.assertEqual(first, build_archive())
        with ZipFile(BytesIO(first)) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(
                archive.namelist(),
                ["DoctorsOrders/DoctorsOrders.toc"],
            )
            name = archive.namelist()[0]
            self.assertEqual(archive.read(name), (ROOT / name).read_bytes())
            self.assertEqual(Path(name).parent.name, Path(name).stem)

    def test_manifest_has_only_metadata_and_no_in_game_dependencies(self):
        toc = (ROOT / "DoctorsOrders" / "DoctorsOrders.toc").read_text()
        lines = [line for line in toc.splitlines() if line.strip()]
        self.assertTrue(all(line.startswith("## ") for line in lines), toc)
        metadata = dict(line[3:].split(": ", 1) for line in lines)
        self.assertEqual(metadata["Interface"], "16001")
        self.assertEqual(metadata["AllowLoadGameType"], "forever")
        self.assertEqual(
            set(metadata["ExcludeLoadGameType"].split(", ")), {"standard", "classic"}
        )
        self.assertFalse(
            {"dependencies", "requireddeps", "dep"} & {key.lower() for key in metadata}
        )


if __name__ == "__main__":
    unittest.main()
