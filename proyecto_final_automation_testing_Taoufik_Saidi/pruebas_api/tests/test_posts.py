import pytest
from pages.posts_api import PostsApi
from utils.logger import logger


api = PostsApi()


@pytest.mark.smoke
def test_get_all_posts():
    """Verifica que se obtienen todos los posts con status 200."""
    response = api.get_all_posts()

    assert response.status_code == 200
    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) > 0
    logger.info(f"Se obtuvieron {len(posts)} posts")


@pytest.mark.smoke
def test_get_post_by_id():
    """Verifica que se obtiene un post especifico y tiene la estructura correcta."""
    response = api.get_post_by_id(1)

    assert response.status_code == 200
    post = response.json()
    assert "id" in post
    assert "title" in post
    assert "body" in post
    assert "userId" in post
    assert post["id"] == 1


@pytest.mark.negativo
def test_get_post_inexistente():
    """Verifica que un post inexistente devuelve 404."""
    response = api.get_post_by_id(99999)

    assert response.status_code == 404


@pytest.mark.smoke
def test_create_post(post_data):
    """Verifica que se puede crear un post con status 201."""
    response = api.create_post(
        post_data["title"],
        post_data["body"],
        post_data["userId"],
    )

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == post_data["title"]
    assert body["body"] == post_data["body"]
    assert body["userId"] == post_data["userId"]
    assert "id" in body
    logger.info(f"Post creado con ID: {body['id']}")


@pytest.mark.smoke
def test_delete_post():
    """Verifica que se puede eliminar un post con status 200."""
    response = api.delete_post(1)

    assert response.status_code == 200
