import os
import chromadb
from sentence_transformers import SentenceTransformer
from llama_cpp import Llama
import re
from datetime import datetime

# --- Configuration et Initialisation (ne changent pas) ---
CHEMIN_ACTUEL = os.path.dirname(os.path.abspath(__file__))
CHEMIN_VECTOR_STORE = os.path.abspath(os.path.join(CHEMIN_ACTUEL, '..', '..', 'preparation_rag', 'vector_store'))
CHEMIN_MODELE_LLM = os.path.abspath(os.path.join(CHEMIN_ACTUEL, '..', '..', 'llm_models', 'tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf'))
NOM_COLLECTION_CHROMA = 'prix_petrole'

collection = None
llm = None
try:
    print("Initialisation de la base de connaissances (ChromaDB)...")
    client_chroma = chromadb.PersistentClient(path=CHEMIN_VECTOR_STORE)
    model_embedding = SentenceTransformer('all-MiniLM-L6-v2')
    collection = client_chroma.get_collection(name=NOM_COLLECTION_CHROMA)
    print("... Base de connaissances initialisée.")
except Exception as e:
    print(f"--- ERREUR CRITIQUE lors de l'initialisation de la base de connaissances : {e} ---")

try:
    print("Chargement du modèle de langue local (TinyLlama)...")
    llm = Llama(model_path=CHEMIN_MODELE_LLM, n_ctx=2048, n_gpu_layers=-1, verbose=False, n_threads=None)
    print("... Modèle de langue local chargé.")
except Exception as e:
    print(f"--- ERREUR CRITIQUE lors du chargement du LLM local : {e} ---")


def poser_question(question: str) -> str:
    if llm is None:
        return "Désolé, le chatbot n'est pas correctement initialisé."

    try:
        print(f"\nQuestion de l'utilisateur : '{question}'")

        # --- ÉTAPE 1 : Détecter si la question concerne le pétrole ---
        mots_cles_petrole = ['pétrole', 'prix', 'brent', 'brut', 'carburant', 'dollar', 'essence', 'diesel']
        question_concerne_petrole = any(mot in question.lower() for mot in mots_cles_petrole) or re.search(r'\b(19\d{2}|20\d{2})\b', question)

        if question_concerne_petrole:
            # --- CAS 1 : La question concerne le pétrole -> On utilise le RAG ---
            print("-> Intention détectée : Question sur le pétrole. Activation du RAG.")
            
            if collection is None:
                return "Désolé, la base de données sur le pétrole n'est pas accessible."

            vecteur_question = model_embedding.encode(question).tolist()
            
            filtre_where = {}
            match_annee = re.search(r'\b(19[8-9]\d|20\d{2})\b', question)
            if match_annee:
                annee = int(match_annee.group(0))
                print(f"Année {annee} détectée. Application du filtre.")
                ts_debut = datetime(annee, 1, 1).timestamp()
                ts_fin = datetime(annee, 12, 31, 23, 59, 59).timestamp()
                filtre_where = {"$and": [{"timestamp": {"$gte": ts_debut}}, {"timestamp": {"$lte": ts_fin}}]}

            if filtre_where:
                resultats = collection.query(query_embeddings=[vecteur_question], n_results=15, where=filtre_where)
            else:
                resultats = collection.query(query_embeddings=[vecteur_question], n_results=15)

            if not resultats or not resultats.get('documents') or not resultats['documents'][0]:
                return "Je n'ai pas d'information pour cette période dans ma base de données."

            contexte = "\n".join(resultats['documents'][0])
            
            prompt = f"""<|system|>
Tu es un analyste de données. Résume les "Données" suivantes pour répondre à la "Question". Sois concis et factuel. Réponds en français.</s>
<|user|>
**Données:**
{contexte}

**Question:**
{question}</s>
<|assistant|>
"""
        else:
            # --- CAS 2 : Question générale -> On n'utilise PAS le RAG ---
            print("-> Intention détectée : Question générale. Mode conversationnel.")
            prompt = f"""<|system|>
Tu es un assistant conversationnel sympathique. Réponds à la question de l'utilisateur en français.</s>
<|user|>
{question}</s>
<|assistant|>
"""

        # --- ÉTAPE 2 : Génération de la réponse (commune aux deux cas) ---
        print("Génération de la réponse par le LLM...")
        output = llm(prompt, max_tokens=200, stop=["</s>", "<|user|>"], echo=False)
        reponse = output['choices'][0]['text'].strip()
        print(f"\nRéponse générée :\n---\n{reponse}\n---")
        
        return reponse

    except Exception as e:
        print(f"--- ERREUR DANS poser_question --- : {e}")
        return f"Une erreur est survenue : {e}"

