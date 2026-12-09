from pathlib import Path
import sys
import subprocess

PROJECT_ROOT = Path(__file__).resolve().parents[2]

NOTEBOOK = PROJECT_ROOT / "notebooks" / "crime_cleaning.ipynb"

subprocess.run(
    [
        sys.executable, "-m", "nbconvert", "--to", "notebook", "--execute","--output", "crime_cleaning_executed.ipynb", str(NOTEBOOK)
    ],
    cwd=PROJECT_ROOT / "notebooks",
    check=True
)