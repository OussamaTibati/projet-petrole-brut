import os
import csv
from datetime import datetime, timezone
# On importe la nouvelle fonction, plus spécifique
from oilprice_api import obtenir_prix_brent

# --- Configuration ---
API_KEY = "ac3388ee7c0516eb13ccc873871b59b0b6b1940ba083e01ebf22fc6750eccf1e"
DOSSIER_DONNEES = 'donnees_brutes'
NOM_FICHIER_CSV = 'prix_brut.csv'
CHEMIN_FICHIER_CSV = os.path.join(DOSSIER_DONNEES, NOM_FICHIER_CSV)

# ... (les fonctions initialiser_csv_si_necessaire et ajouter_donnee_au_csv ne changent pas) ...
def initialiser_csv_si_necessaire():
    os.makedirs(DOSSIER_DONNEES, exist_ok=True)
    if not os.path.exists(CHEMIN_FICHIER_CSV):
        with open(CHEMIN_FICHIER_CSV, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['datetime_utc', 'type_petrole', 'prix_usd'])

def ajouter_donnee_au_csv(timestamp, type_petrole, prix):
    with open(CHEMIN_FICHIER_CSV, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, type_petrole, prix])
    print(f"Donnée ajoutée : {timestamp}, {type_petrole}, {prix} USD")

# --- Script Principal ---
if __name__ == "__main__":
    print("--- Début du script de collecte (v3) ---")

    if API_KEY == "VOTRE_CLE_API":
        print("\n!!! ATTENTION : Veuillez remplacer 'VOTRE_CLE_API' dans le script run_collecte.py !!!\n")
    else:
        initialiser_csv_si_necessaire()
        
        timestamp_actuel = datetime.now(timezone.utc).isoformat()

        print("\nTentative de récupération du prix du Brent...")
        
        # On appelle directement la fonction pour le Brent
        prix = obtenir_prix_brent(API_KEY)
        
        if prix is not None:
            # On enregistre 'brent' comme type de pétrole
            ajouter_donnee_au_csv(timestamp_actuel, 'brent', prix)
        else:
            print("Échec de la récupération du prix du Brent.")

    print("\n--- Fin du script de collecte (v3) ---")
import os
import csv
from datetime import datetime, timezone
# On importe la nouvelle fonction, plus spécifique
from oilprice_api import obtenir_prix_brent

# --- Configuration ---
API_KEY = "VOTRE_CLE_API"
DOSSIER_DONNEES = 'donnees_brutes'
NOM_FICHIER_CSV = 'prix_brut.csv'
CHEMIN_FICHIER_CSV = os.path.join(DOSSIER_DONNEES, NOM_FICHIER_CSV)

# ... (les fonctions initialiser_csv_si_necessaire et ajouter_donnee_au_csv ne changent pas) ...
def initialiser_csv_si_necessaire():
    os.makedirs(DOSSIER_DONNEES, exist_ok=True)
    if not os.path.exists(CHEMIN_FICHIER_CSV):
        with open(CHEMIN_FICHIER_CSV, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['datetime_utc', 'type_petrole', 'prix_usd'])

def ajouter_donnee_au_csv(timestamp, type_petrole, prix):
    with open(CHEMIN_FICHIER_CSV, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, type_petrole, prix])
    print(f"Donnée ajoutée : {timestamp}, {type_petrole}, {prix} USD")

# --- Script Principal ---
if __name__ == "__main__":
    print("--- Début du script de collecte (v3) ---")

    if API_KEY == "VOTRE_CLE_API":
        print("\n!!! ATTENTION : Veuillez remplacer 'VOTRE_CLE_API' dans le script run_collecte.py !!!\n")
    else:
        initialiser_csv_si_necessaire()
        
        timestamp_actuel = datetime.now(timezone.utc).isoformat()

        print("\nTentative de récupération du prix du Brent...")
        
        # On appelle directement la fonction pour le Brent
        prix = obtenir_prix_brent(API_KEY)
        
        if prix is not None:
            # On enregistre 'brent' comme type de pétrole
            ajouter_donnee_au_csv(timestamp_actuel, 'brent', prix)
        else:
            print("Échec de la récupération du prix du Brent.")

    print("\n--- Fin du script de collecte (v3) ---")
