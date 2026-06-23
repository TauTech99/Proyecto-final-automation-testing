import pytest
from pages.users_api import UsersApi
from utils.logger import logger


api = UsersApi()


@pytest.mark.smoke
def test_get_all_users():
    """Verifica que se obtienen todos los usuarios con status 200."""
    response = api.get_all_users()

    assert response.status_code == 200
    users = response.json()
    assert isinstance(users, list)
    assert len(users) == 10
    logger.info(f"Se obtuvieron {len(users)} usuarios")


@pytest.mark.smoke
def test_get_user_by_id():
    """Verifica que se obtiene un usuario y tiene la estructura esperada."""
    response = api.get_user_by_id(1)

    assert response.status_code == 200
    user = response.json()
    assert "id" in user
    assert "name" in user
    assert "username" in user
    assert "email" in user
    assert "address" in user
    assert "phone" in user
    assert user["id"] == 1
    logger.info(f"Usuario obtenido: {user['name']}")


@pytest.mark.smoke
def test_create_user(user_data):
    """Verifica que se puede crear un usuario con status 201."""
    response = api.create_user(
        user_data["name"],
        user_data["username"],
        user_data["email"],
    )

    assert response.status_code == 201
    body = response.json()
    assert body["name"] == user_data["name"]
    assert body["username"] == user_data["username"]
    assert body["email"] == user_data["email"]
    assert "id" in body
    logger.info(f"Usuario creado con ID: {body['id']}")


@pytest.mark.smoke
def test_encadenamiento_crear_y_obtener(user_data):
    """Encadenamiento: crea un usuario y luego lo intenta obtener."""
    response_create = api.create_user(
        user_data["name"],
        user_data["username"],
        user_data["email"],
    )
    assert response_create.status_code == 201
    created_id = response_create.json()["id"]
    logger.info(f"Encadenamiento — Usuario creado con ID: {created_id}")

    response_get = api.get_user_by_id(created_id)
    logger.info(f"Encadenamiento — GET /users/{created_id} status: {response_get.status_code}")
    # JSONPlaceholder no persiste datos reales, por lo que el GET devuelve {}
    # Pero validamos que la petición se ejecutó correctamente
    assert response_get.status_code in [200, 404]
