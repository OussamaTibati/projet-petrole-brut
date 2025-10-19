from flask import Flask, render_template, request, jsonify
from waitress import serve
from flask_cors import CORS # Importez CORS
import sys
import logging

# --- Configuration du logging ---
logging.basicConfig(stream=sys.stdout, level=logging.INFO)
logger = logging.getLogger('waitress')
logger.setLevel(logging.INFO)

# --- Initialisation ---
print("==================================================")
print("=== DÉMARRAGE DE L'APPLICATION CHATBOT PÉTROLE ===")
print("==================================================")

# On définit l'application Flask d'abord
app = Flask(__name__)

# --- CORRECTION CORS : Initialisation explicite de CORS ---
# Autoriser les requêtes depuis l'origine de votre application React (localhost:3000)
CORS(app, resources={r"/*": {"origins": "http://localhost:3000"}})

print("\n[ÉTAPE 1/4] Application Flask définie et CORS configuré.")

# On déclare une variable globale pour le chatbot
chatbot_module = None

# --- Fonctions de l'application ---
@app.route('/')
def index():
    print("-> Requête reçue pour la page d'accueil.")
    # Le frontend React gère l'affichage, cette route n'est plus directement utilisée par le navigateur pour l'interface principale.
    # On peut la laisser pour des tests ou des pages statiques si besoin.
    return "Bienvenue sur l'API du Chatbot. Accédez au frontend React sur http://localhost:3000"

@app.route('/ask', methods=['POST'])
def ask():
    print("-> Requête reçue sur /ask.")
    user_question = request.json.get('question')
    if not user_question:
        print("   Erreur : Question non fournie.")
        return jsonify({'error': 'Question non fournie'}), 400
    
    # On s'assure que le chatbot est chargé
    if chatbot_module is None:
        print("   Erreur : Le module chatbot n'est pas chargé.")
        return jsonify({'reponse': 'Erreur: le chatbot n\'est pas initialisé.'}), 500

    answer = chatbot_module.poser_question(user_question)
    print(f"   Réponse générée par le chatbot: {answer[:50]}...") # Log de la réponse
    return jsonify({'reponse': answer})

# --- Point d'entrée principal ---
if __name__ == '__main__':
    print("\n[ÉTAPE 2/4] Début du chargement des modèles (peut être long)...")
    try:
        # On importe le module ici, ce qui déclenche le chargement des modèles
        from chatbot import rag_chatbot
        chatbot_module = rag_chatbot # On assigne le module à notre variable globale

        if chatbot_module.collection is None or chatbot_module.llm is None:
            print("\n--- ERREUR FATALE : Un des modèles n'a pas pu être initialisé. ---")
            sys.exit(1)
        
        print("... Modèles chargés avec succès !")

    except Exception as e:
        print(f"\n--- ERREUR FATALE lors du chargement des modèles : {e} ---")
        sys.exit(1)

    print("\n[ÉTAPE 3/4] Initialisation de l'application web complète.")
    # Toutes les initialisations sont terminées.

    print("\n[ÉTAPE 4/4] Lancement du serveur de production Waitress...")
    print("Le serveur est prêt à recevoir des requêtes sur http://localhost:5000" )
    
    # On lance le serveur seulement maintenant
    serve(app, host='0.0.0.0', port=5000)