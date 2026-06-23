from behave import given, when, then
from pages.posts_api import PostsApi


@given("que el servicio de posts está disponible")
def step_impl(context):
    context.posts_api = PostsApi()


@when("solicito todos los posts")
def step_impl(context):
    context.response = context.posts_api.get_all_posts()


@when("solicito el post con ID {post_id:d}")
def step_impl(context, post_id):
    context.response = context.posts_api.get_post_by_id(post_id)


@when('creo un post con título "{title}" y cuerpo "{body}" para el usuario {user_id:d}')
def step_impl(context, title, body, user_id):
    context.response = context.posts_api.create_post(title, body, user_id)


@when("elimino el post con ID {post_id:d}")
def step_impl(context, post_id):
    context.response = context.posts_api.delete_post(post_id)


@then("la respuesta tiene código {status_code:d}")
def step_impl(context, status_code):
    assert context.response.status_code == status_code, (
        f"Esperado {status_code}, obtenido {context.response.status_code}"
    )


@then("la respuesta contiene una lista con más de {count:d} elementos")
def step_impl(context, count):
    data = context.response.json()
    assert isinstance(data, list)
    assert len(data) > count, f"Esperado más de {count}, obtenido {len(data)}"


@then('el post contiene los campos "{fields}"')
def step_impl(context, fields):
    post = context.response.json()
    for field in fields.split(", "):
        assert field in post, f"Campo '{field}' no encontrado en el post"


@then('el campo "{field}" tiene el valor {value:d}')
def step_impl(context, field, value):
    data = context.response.json()
    assert data[field] == value, f"Esperado {field}={value}, obtenido {data[field]}"


@then('el post creado tiene título "{title}"')
def step_impl(context, title):
    body = context.response.json()
    assert body["title"] == title, f"Esperado '{title}', obtenido '{body['title']}'"


@then('el post creado tiene cuerpo "{body_text}"')
def step_impl(context, body_text):
    body = context.response.json()
    assert body["body"] == body_text, f"Esperado '{body_text}', obtenido '{body['body']}'"


@then('la respuesta contiene el campo "{field}"')
def step_impl(context, field):
    data = context.response.json()
    assert field in data, f"Campo '{field}' no encontrado en la respuesta"
