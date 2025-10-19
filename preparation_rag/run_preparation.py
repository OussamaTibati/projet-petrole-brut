import os
import chromadb
import shutil
import pickle

CHEMIN_VECTOR_STORE = 'vector_store'
NOM_COLLECTION_CHROMA = 'prix_petrole'
CHEMIN_DONNEES_PRECALCULEES = 'pre_vectorized_data.pkl'
TAILLE_LOT = 1000 # On réduit la taille par sécurité

print("--- Début de l'Ingestion Finale dans ChromaDB (v11) ---")

# 1. Vérifier si les données pré-calculées existent
if not os.path.exists(CHEMIN_DONNEES_PRECALCULEES):
    print(f"Erreur : Le fichier de données pré-vectorisées '{CHEMIN_DONNEES_PRECALCULEES}' n'a pas été trouvé.")
    print("Veuillez d'abord exécuter le script 'pre_vectorize.py'.")
    exit()

# 2. Supprimer l'ancienne base pour être sûr
if os.path.exists(CHEMIN_VECTOR_STORE):
    shutil.rmtree(CHEMIN_VECTOR_STORE)
    print("Ancienne base de données supprimée.")

# 3. Charger les données pré-calculées
print(f"Chargement des données depuis {CHEMIN_DONNEES_PRECALCULEES}...")
with open(CHEMIN_DONNEES_PRECALCULEES, 'rb') as f:
    data = pickle.load(f)

# 4. Initialiser ChromaDB
print("Initialisation de ChromaDB...")
client = chromadb.PersistentClient(path=CHEMIN_VECTOR_STORE)
collection = client.create_collection(name=NOM_COLLECTION_CHROMA) # Pas besoin d'embedding function ici

# 5. Ajouter les données par lots
total_a_ajouter = len(data['ids'])
print(f"Début de l'ajout de {total_a_ajouter} documents pré-vectorisés...")

for i in range(0, total_a_ajouter, TAILLE_LOT):
    print(f"  -> Ajout du lot n°{i // TAILLE_LOT + 1}...")
    collection.add(
        ids=data['ids'][i:i + TAILLE_LOT],
        embeddings=data['embeddings'][i:i + TAILLE_LOT],
        documents=data['documents'][i:i + TAILLE_LOT],
        metadatas=data['metadatas'][i:i + TAILLE_LOT]
    )
    print(f"  Lot ajouté. Total dans la base : {collection.count()}")

print(f"\n--- SUCCÈS ! Ingestion terminée. {collection.count()} documents dans la base. ---")
