from pathlib import Path
import sys
import subprocess

ROOT = Path(__file__).resolve().parent
PYTHON = sys.executable

STEPS = [
    ("Check raw data", "scripts/acquire_data.py"),
    ("Verify raw data integrity", "scripts/verify_checksums.py"),
    ("Process energy data", "scripts/run_energy.py"),
    ("Process ACS data", "scripts/run_acs.py"),
    ("Process crime data", "scripts/run_crime.py"),
    ("Run geospatial analysis", "scripts/run_geodata.py"),
]

for desc, script in STEPS:
    print(f"\n {desc} ")
    subprocess.run(
        [PYTHON, str(ROOT / script)],
        cwd=ROOT,
        check=True
    )

print("\nWorkflow completed")