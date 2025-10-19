import requests

def obtenir_prix_brent(api_key: str):
    """
    Récupère le prix actuel du pétrole Brent via l'endpoint 'latest' de OilPriceAPI.
    Cet endpoint semble être le seul fonctionnel avec le plan gratuit.

    Args:
        api_key: Votre clé d'API personnelle.

    Returns:
        Le prix actuel du Brent sous forme de nombre (float), ou None si une erreur survient.
    """
    # On utilise l'URL qui a fonctionné lors du premier test
    url = "https://api.oilpriceapi.com/v1/prices/latest"
    
    headers = {
        "Authorization": f"Token {api_key}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get(url, headers=headers )
        
        if response.status_code == 200:
            data = response.json()
            # On vérifie que la réponse contient bien le code attendu
            if data.get('data') and data['data'].get('code') == 'BRENT_CRUDE_USD':
                price = float(data['data']['price'])
                print(f"Prix du Brent récupéré avec succès : {price} USD")
                return price
            else:
                print("Erreur : La réponse de l'API ne contient pas le prix du Brent attendu.")
                print("Réponse de l'API :", data)
                return None
        else:
            print(f"Erreur lors de l'appel à l'API. Statut : {response.status_code}")
            print("Réponse :", response.text)
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"Une erreur de connexion est survenue : {e}")
        return None
