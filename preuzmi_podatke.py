"""Skida dataset SP Air Quality sa Kaggle-a u data/raw/sp_air_quality.csv."""
import shutil
from pathlib import Path

import kagglehub

CILJ = Path(__file__).parent / "data" / "raw" / "sp_air_quality.csv"

if CILJ.exists():
    print("Dataset već postoji:", CILJ)
else:
    folder = Path(kagglehub.dataset_download("amandalk/sp-air-quality"))
    CILJ.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(folder / "sp_air_quality.csv", CILJ)
    print("Sačuvano:", CILJ)
