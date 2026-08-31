import requests


BASE_URL = "https://api.oilpriceapi.com/v1/prices/latest"
REQUEST_TIMEOUT = 10


def obtenir_prix_brent(api_key):
    """Retrieve the latest available Brent oil price."""

    headers = {
        "Authorization": f"Token {api_key}",
        "Content-Type": "application/json",
    }

    try:
        response = requests.get(
            BASE_URL,
            headers=headers,
            timeout=REQUEST_TIMEOUT,
        )

        response.raise_for_status()

        data = response.json()

        return data["data"]["price"]

    except requests.RequestException as exc:
        print(f"Erreur lors de l'appel OilPriceAPI : {exc}")

    except (KeyError, TypeError, ValueError) as exc:
        print(f"Réponse OilPriceAPI invalide : {exc}")

    return None