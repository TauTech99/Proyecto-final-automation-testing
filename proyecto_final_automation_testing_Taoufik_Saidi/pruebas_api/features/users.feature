# language: es

Característica: Gestión de Usuarios en JSONPlaceholder
  Como tester de API
  Quiero verificar los endpoints de usuarios
  Para asegurar que funcionan correctamente

  @smoke
  Escenario: Obtener todos los usuarios
    Dado que el servicio de usuarios está disponible
    Cuando solicito todos los usuarios
    Entonces la respuesta tiene código 200
    Y la respuesta contiene exactamente 10 usuarios

  @smoke
  Escenario: Obtener un usuario por ID
    Dado que el servicio de usuarios está disponible
    Cuando solicito el usuario con ID 1
    Entonces la respuesta tiene código 200
    Y el usuario contiene los campos "id, name, username, email, address, phone"
    Y el campo "id" tiene el valor 1

  @smoke
  Escenario: Crear un nuevo usuario
    Dado que el servicio de usuarios está disponible
    Cuando creo un usuario con nombre "Test BDD User", username "bdd_tester" y email "bdd@testing.com"
    Entonces la respuesta tiene código 201
    Y el usuario creado tiene nombre "Test BDD User"
    Y el usuario creado tiene username "bdd_tester"
    Y el usuario creado tiene email "bdd@testing.com"
    Y la respuesta contiene el campo "id"

  @smoke
  Escenario: Encadenamiento crear y obtener usuario
    Dado que el servicio de usuarios está disponible
    Cuando creo un usuario con nombre "Encadenado", username "chain_user" y email "chain@test.com"
    Entonces la respuesta tiene código 201
    Cuando solicito el usuario creado por su ID
    Entonces la respuesta tiene código 200 o 404
