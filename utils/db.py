import requests
import logging
import datetime

from utils.settings import API_URL, ACCESS_TOKEN
logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

def get_link_by_id(id):
    # Создаем таблицу Users
    data = {
        "uid": id
    }
    response = requests.get(f"{API_URL}/share/get", headers={'Authorization': f'Bearer {ACCESS_TOKEN}'}, json=data)
    if response.status_code == 404:
        raise ValueError
    response.raise_for_status()
    return response.json()


def create_link():
    # Создаем таблицу Users
    data = {
        "user_id": 31,
        "urls": {"youtube": "https://www.youtube.com/watch?v=Fhg3KsDkMJM&list=RDytSIJdRFrAk&index=17"} 
        
    }
    response = requests.post(f"{API_URL}/share/create", headers={'Authorization': f'Bearer {ACCESS_TOKEN}'}, json=data)
    response.raise_for_status()
    return response


if __name__ == '__main__':
    get_link_by_id("5e065538a7f84d64a1fbdfa39c02d885")