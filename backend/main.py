import os # Libreria estandar de Python que es utilizada para interactuar con el S.O. y en este caso se usa para leer el puerto que nos asignara Railway
import uvicorn # Es el servidor de aplicaciones, es el motor que mantiene encendido el programa y escuchando las peticiones en internet.
from fastapi import FastAPI # Importamos el marco de trabajo (Framework) con el que construiremos nuestras rutas y logicas.

app = FastAPI() # Creacion de la instancia de la aplicacion el objeto "app" es el que contendra todas las rutas como /login, etc. Este es el cerebro del Backend.

# Aca ira la logica correspondiente 

if __name__ == "__main__": # Esto es una nueva convencion de python, el significado seria "Si este archivo se esta ejecutando directamente (y no siendo importado por otro) haz lo siguiente", en pocas palabras es el punto de partida oficial.
    #Aca Railway inyecta automaticamente la variable PORT
    port = int(os.environ.get("PORT",8000)) # Busca si el servidor a definido un puerto en especifico "Ejemplo puerto 8000" y luego convierte el valor en un numero entero.
    uvicorn.run(app, host="0.0.0.0", port=port()) # Es la orden de encendido al motor, "app" le decimos que ejecute la instancia de FastAPI que se creo arriba y luego en "host" indica que acepta conexiones de cualquier direccion IP y "port" le pasa el puerto calculado anteriormente.