from behave import given, when, then
from pages.users_api import UsersApi


@given("que el servicio de usuarios está disponible")
def step_impl(context):
    context.users_api = UsersApi()


@when("solicito todos los usuarios")
def step_impl(context):
    context.response = context.users_api.get_all_users()


@when("solicito el usuario con ID {user_id:d}")
def step_impl(context, user_id):
    context.response = context.users_api.get_user_by_id(user_id)


@when('creo un usuario con nombre "{name}", username "{username}" y email "{email}"')
def step_impl(context, name, username, email):
    context.response = context.users_api.create_user(name, username, email)
    context.created_user_id = context.response.json().get("id")


@when("solicito el usuario creado por su ID")
def step_impl(context):
    context.response = context.users_api.get_user_by_id(context.created_user_id)


@then("la respuesta contiene exactamente {count:d} usuarios")
def step_impl(context, count):
    users = context.response.json()
    assert isinstance(users, list)
    assert len(users) == count, f"Esperado {count}, obtenido {len(users)}"


@then('el usuario contiene los campos "{fields}"')
def step_impl(context, fields):
    user = context.response.json()
    for field in fields.split(", "):
        assert field in user, f"Campo '{field}' no encontrado en el usuario"


@then('el usuario creado tiene nombre "{name}"')
def step_impl(context, name):
    body = context.response.json()
    assert body["name"] == name, f"Esperado '{name}', obtenido '{body['name']}'"


@then('el usuario creado tiene username "{username}"')
def step_impl(context, username):
    body = context.response.json()
    assert body["username"] == username, f"Esperado '{username}', obtenido '{body['username']}'"


@then('el usuario creado tiene email "{email}"')
def step_impl(context, email):
    body = context.response.json()
    assert body["email"] == email, f"Esperado '{email}', obtenido '{body['email']}'"


@then("la respuesta tiene código 200 o 404")
def step_impl(context):
    assert context.response.status_code in [200, 404], (
        f"Esperado 200 o 404, obtenido {context.response.status_code}"
    )
