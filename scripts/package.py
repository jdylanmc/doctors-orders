"""Build a byte-reproducible, runtime-only addon archive with Python's stdlib."""

from io import BytesIO
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_FILES = (
    "DoctorsOrders/DoctorsOrders.toc",
    "DoctorsOrders/DoctorsOrders.lua",
)


def build_archive():
    output = BytesIO()
    with ZipFile(output, "w", compression=ZIP_STORED) as archive:
        for name in RUNTIME_FILES:
            entry = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, (ROOT / name).read_bytes())
    return output.getvalue()


if __name__ == "__main__":
    destination = ROOT / "dist" / "DoctorsOrders.zip"
    destination.parent.mkdir(exist_ok=True)
    destination.write_bytes(build_archive())
    print(destination)
