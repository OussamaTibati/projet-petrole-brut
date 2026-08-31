import csv
import os
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

from oilprice_api import obtenir_prix_brent


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = Path(__file__).resolve().parent / "donnees_brutes"
CSV_PATH = DATA_DIR / "prix_brut.csv"

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")


def initialiser_csv_si_necessaire():
    """Create the data directory and CSV file if necessary."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not CSV_PATH.exists():
        with CSV_PATH.open(
            mode="w",
            newline="",
            encoding="utf-8",
        ) as fichier:
            writer = csv.writer(fichier)
            writer.writerow(
                ["datetime_utc", "type_petrole", "prix_usd"]
            )


def ajouter_donnee_au_csv(timestamp, type_petrole, prix):
    """Append a new oil price observation to the CSV file."""
    with CSV_PATH.open(
        mode="a",
        newline="",
        encoding="utf-8",
    ) as fichier:
        writer = csv.writer(fichier)
        writer.writerow([timestamp, type_petrole, prix])

    print(
        f"Donnée ajoutée : "
        f"{timestamp}, {type_petrole}, {prix} USD"
    )


def main():
    """Collect the latest Brent oil price."""

    api_key = os.getenv("OILPRICE_API_KEY")

    if not api_key:
        raise RuntimeError(
            "OILPRICE_API_KEY n'est pas définie. "
            "Ajoutez-la dans le fichier .env."
        )

    initialiser_csv_si_necessaire()

    timestamp_actuel = datetime.now(timezone.utc).isoformat()

    prix = obtenir_prix_brent(api_key)

    if prix is None:
        print("Échec de la récupération du prix du Brent.")
        return

    ajouter_donnee_au_csv(
        timestamp_actuel,
        "brent",
        prix,
    )


if __name__ == "__main__":
    main()