import os
import pandas as pd
from sentence_transformers import SentenceTransformer
import pickle # Pour sauvegarder les résultats

CHEMIN_FICHIER_CSV = os.path.join('..', 'collecte_donnees', 'donnees_brutes', 'prix_brut.csv')
CHEMIN_SAUVEGARDE = 'pre_vectorized_data.pkl'

print("--- Début de la Pré-Vectorisation ---")

# 1. Charger le modèle d'embedding
try:
    print("Chargement du modèle d'embedding...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    print("Modèle chargé.")
except Exception as e:
    print(f"Erreur lors du chargement du modèle: {e}")
    exit()

# 2. Lire et préparer les données
try:
    df = pd.read_csv(CHEMIN_FICHIER_CSV, header=None, skiprows=1)
    df.columns = ['datetime_utc', 'type_petrole', 'prix_usd']
    df['datetime_utc'] = pd.to_datetime(df['datetime_utc'], format='ISO8601', errors='coerce')
    df.dropna(subset=['datetime_utc'], inplace=True)
    print(f"{len(df)} lignes de données prêtes à être traitées.")
except Exception as e:
    print(f"Erreur lors de la lecture du CSV: {e}")
    exit()

# 3. Créer les phrases
phrases = []
for _, row in df.iterrows():
    date_lisible = row['datetime_utc'].strftime('%d %B %Y à %H:%M UTC')
    phrase = (f"Le {date_lisible}, le prix du pétrole de type '{row['type_petrole']}' "
              f"était de {row['prix_usd']:.2f} dollars américains.")
    phrases.append(phrase)

# 4. Vectoriser toutes les phrases (c'est l'étape la plus longue)
print(f"Début de la vectorisation de {len(phrases)} phrases. Cela va prendre plusieurs minutes...")
embeddings = model.encode(phrases, show_progress_bar=True)
print("Vectorisation terminée.")

# 5. Sauvegarder les résultats dans un fichier
donnees_a_sauvegarder = {
    'ids': [f"prix_{index}" for index, row in df.iterrows()],
    'documents': phrases,
    'embeddings': embeddings.tolist(), # Convertir en liste pour la compatibilité
    'metadatas': [{'type_petrole': row['type_petrole'], 'prix': row['prix_usd'], 'timestamp': row['datetime_utc'].timestamp()} for _, row in df.iterrows()]
}

print(f"Sauvegarde des données pré-vectorisées dans {CHEMIN_SAUVEGARDE}...")
with open(CHEMIN_SAUVEGARDE, 'wb') as f:
    pickle.dump(donnees_a_sauvegarder, f)

print("\n--- Pré-Vectorisation terminée avec succès ! ---")
