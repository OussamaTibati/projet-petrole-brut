# =============================================================================
# API FLASK POUR SERVIR LE MODÈLE DE PRÉDICTION
# =============================================================================
# Objectif : Charger le modèle Prophet entraîné et exposer une route
#            pour obtenir les prédictions des prix futurs.
# =============================================================================

import os
import joblib
from flask import Flask, jsonify
from flask_cors import CORS
import pandas as pd

print("Démarrage de l'API de prédiction...")

# --- Configuration ---
# On crée l'application Flask
app = Flask(__name__)
# On active CORS pour autoriser les requêtes depuis notre autre application web
CORS(app)

# Chemin vers le modèle sauvegardé
chemin_modele = os.path.join('modele_sauvegarde', 'modele_prix_brut.pkl')
modele = None

# --- Chargement du modèle ---
try:
    print(f"Chargement du modèle depuis : {chemin_modele}")
    modele = joblib.load(chemin_modele)
    print("... Modèle chargé avec succès !")
except FileNotFoundError:
    print(f"--- ERREUR CRITIQUE : Le fichier du modèle '{chemin_modele}' n'a pas été trouvé. ---")
    print("Veuillez d'abord exécuter le notebook d'entraînement (1_entrainement_modele.ipynb).")
except Exception as e:
    print(f"--- ERREUR inattendue lors du chargement du modèle : {e} ---")


# --- Définition de la route de l'API ---
@app.route('/predict', methods=['GET'])
def predict():
    """
    Cette fonction est appelée lorsque quelqu'un accède à l'URL /predict.
    Elle utilise le modèle chargé pour prédire les 90 prochains jours.
    """
    if modele is None:
        # Si le modèle n'a pas pu être chargé, on renvoie une erreur.
        return jsonify({"erreur": "Le modèle de prédiction n'est pas disponible."}), 500

    try:
        print("\n-> Requête reçue sur /predict. Génération des prédictions...")
        
        # 1. Créer le dataframe des dates futures
        # On prédit pour les 90 prochains jours.
        futur = modele.make_future_dataframe(periods=90)
        
        # 2. Faire la prédiction
        previsions = modele.predict(futur)
        print("... Prédictions générées.")
        
        # 3. Formater les résultats pour les renvoyer en JSON
        # On ne garde que les 90 derniers jours (les jours prédits)
        resultats_predits = previsions.tail(90)
        
        # On sélectionne les colonnes qui nous intéressent
        # 'ds': la date
        # 'yhat': la prédiction principale
        # 'yhat_lower': la borne inférieure de l'intervalle de confiance
        # 'yhat_upper': la borne supérieure de l'intervalle de confiance
        resultats_formates = resultats_predits[['ds', 'yhat', 'yhat_lower', 'yhat_upper']]
        
        # On convertit les dates en chaînes de caractères pour le JSON
        resultats_formates['ds'] = resultats_formates['ds'].dt.strftime('%Y-%m-%d')
        
        # On convertit le dataframe en dictionnaire
        output = resultats_formates.to_dict(orient='records')
        
        # On renvoie le dictionnaire au format JSON
        return jsonify(output)

    except Exception as e:
        print(f"--- ERREUR lors de la génération des prédictions : {e} ---")
        return jsonify({"erreur": "Une erreur est survenue pendant la prédiction."}), 500


# --- Lancement du serveur ---
if __name__ == '__main__':
    # On lance le serveur sur le port 5001 pour ne pas entrer en conflit
    # avec notre autre application (le chatbot) qui tourne sur le port 5000.
    # host='0.0.0.0' permet d'y accéder depuis l'extérieur du conteneur si besoin.
    print("\nAPI de prédiction prête.")
    print("Le serveur va démarrer sur http://localhost:5001" )
    app.run(host='0.0.0.0', port=5001, debug=False)

