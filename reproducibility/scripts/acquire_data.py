from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data" / "raw"

REQUIRED_FILES = [
    DATA_DIR / "chicago_energy_raw.csv",
    DATA_DIR / "acs_2023" / "ACSDT5Y2023.B17001-Data.csv",
    DATA_DIR / "crime.csv",
    PROJECT_ROOT / "data" / "boundaries" / "community_area.geojson",
]

missing_files = []
for file in REQUIRED_FILES:
    if not file.exists():
        missing_files.append(file)
if missing_files:
    print("The following required files are missing:")
    for file in missing_files:
        print(file)

    print("\nPlease download crime.csv from the project Box folder:")
    print("https://uofi.app.box.com/s/rtl85w6ni3hawo65pkbn0sh2t8czjk24")
    print("Place it in the project's data/raw folder.")
    raise SystemExit("Workflow stopped: required data files are missing.")
else:
    print("All required local files are present!")