import requests
from utils.logger import logger


class PostsApi:

    BASE_URL = "https://jsonplaceholder.typicode.com"

    def get_all_posts(self):
        logger.info("GET /posts — Obteniendo todos los posts")
        response = requests.get(f"{self.BASE_URL}/posts")
        logger.info(f"Response status: {response.status_code}")
        return response

    def get_post_by_id(self, post_id):
        logger.info(f"GET /posts/{post_id} — Obteniendo post por ID")
        response = requests.get(f"{self.BASE_URL}/posts/{post_id}")
        logger.info(f"Response status: {response.status_code}")
        return response

    def create_post(self, title, body, user_id):
        data = {
            "title": title,
            "body": body,
            "userId": user_id,
        }
        logger.info(f"POST /posts — Creando post: {title}")
        response = requests.post(f"{self.BASE_URL}/posts", json=data)
        logger.info(f"Response status: {response.status_code}")
        return response

    def delete_post(self, post_id):
        logger.info(f"DELETE /posts/{post_id} — Eliminando post")
        response = requests.delete(f"{self.BASE_URL}/posts/{post_id}")
        logger.info(f"Response status: {response.status_code}")
        return response
