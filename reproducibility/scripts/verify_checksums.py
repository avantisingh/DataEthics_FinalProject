
from pathlib import Path
import hashlib
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[2]
MANIFEST = PROJECT_ROOT / "data" / "checksums.sha256"

FILES = [
    "data/raw/chicago_energy_raw.csv",
    "data/raw/acs_2023/ACSDT5Y2023.B17001-Data.csv",
    "data/raw/crime.csv",
    "data/boundaries/community_area.geojson",
]


def calculate_sha256(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def create_manifest():
    lines = []

    for relative_path in FILES:
        file_path = PROJECT_ROOT / relative_path

        if not file_path.exists():
            print(f"Missing file: {relative_path}")
            return False

        file_hash = calculate_sha256(file_path)
        lines.append(f"{file_hash}  {relative_path}")
        print(f"Recorded: {relative_path}")

    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text("\n".join(lines) + "\n")

    print(f"\nChecksum manifest created: {MANIFEST}")
    return True


def verify_manifest():
    if not MANIFEST.exists():
        print("Checksum manifest not found. Create it first.")
        return False

    expected = {}

    for line in MANIFEST.read_text().splitlines():
        if line.strip():
            file_hash, relative_path = line.split(maxsplit=1)
            expected[relative_path.strip()] = file_hash

    success = True

    for relative_path in FILES:
        file_path = PROJECT_ROOT / relative_path

        if not file_path.exists():
            print(f"MISSING: {relative_path}")
            success = False
            continue

        if relative_path not in expected:
            print(f"NO REFERENCE HASH: {relative_path}")
            success = False
            continue

        actual_hash = calculate_sha256(file_path)

        if actual_hash == expected[relative_path]:
            print(f"PASS: {relative_path}")
        else:
            print(f"FAIL: {relative_path} - checksum mismatch")
            success = False

    return success


if __name__ == "__main__":
    if "--create" in sys.argv:
        success = create_manifest()
    else:
        success = verify_manifest()

    sys.exit(0 if success else 1)
