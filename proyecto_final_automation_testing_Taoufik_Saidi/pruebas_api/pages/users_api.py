import requests
from utils.logger import logger


class UsersApi:

    BASE_URL = "https://jsonplaceholder.typicode.com"

    def get_all_users(self):
        logger.info("GET /users — Obteniendo todos los usuarios")
        response = requests.get(f"{self.BASE_URL}/users")
        logger.info(f"Response status: {response.status_code}")
        return response

    def get_user_by_id(self, user_id):
        logger.info(f"GET /users/{user_id} — Obteniendo usuario por ID")
        response = requests.get(f"{self.BASE_URL}/users/{user_id}")
        logger.info(f"Response status: {response.status_code}")
        return response

    def create_user(self, name, username, email):
        data = {
            "name": name,
            "username": username,
            "email": email,
        }
        logger.info(f"POST /users — Creando usuario: {username}")
        response = requests.post(f"{self.BASE_URL}/users", json=data)
        logger.info(f"Response status: {response.status_code}")
        return response
