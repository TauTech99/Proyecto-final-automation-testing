# language: es

Característica: Gestión de Posts en JSONPlaceholder
  Como tester de API
  Quiero verificar los endpoints de posts
  Para asegurar que funcionan correctamente

  @smoke
  Escenario: Obtener todos los posts
    Dado que el servicio de posts está disponible
    Cuando solicito todos los posts
    Entonces la respuesta tiene código 200
    Y la respuesta contiene una lista con más de 0 elementos

  @smoke
  Escenario: Obtener un post por ID
    Dado que el servicio de posts está disponible
    Cuando solicito el post con ID 1
    Entonces la respuesta tiene código 200
    Y el post contiene los campos "id, title, body, userId"
    Y el campo "id" tiene el valor 1

  @negativo
  Escenario: Obtener un post inexistente
    Dado que el servicio de posts está disponible
    Cuando solicito el post con ID 99999
    Entonces la respuesta tiene código 404

  @smoke
  Escenario: Crear un nuevo post
    Dado que el servicio de posts está disponible
    Cuando creo un post con título "Post de prueba BDD" y cuerpo "Contenido BDD" para el usuario 1
    Entonces la respuesta tiene código 201
    Y el post creado tiene título "Post de prueba BDD"
    Y el post creado tiene cuerpo "Contenido BDD"
    Y la respuesta contiene el campo "id"

  @smoke
  Escenario: Eliminar un post
    Dado que el servicio de posts está disponible
    Cuando elimino el post con ID 1
    Entonces la respuesta tiene código 200
