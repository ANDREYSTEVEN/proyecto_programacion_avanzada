/* Rutas Backend (API Railway) */ --> Manejan la logica "detras de escena"

- POST /auth/register --> Esto se encargara del registro de usuario y configuracion de "contactos de confianza".

- POST /secrets/store --> Esto guardara las contraseñas o informacion cifrada para temas de seguridad.

- GET /secrets/list --> Esto listara los recordatorios activos del usuario.

- POST /status/check-in --> Esto sera un boton que el usuario presiona mensualmente para decir "Estoy Vivo".

- POST /trigger/activate --> Esto es una ruta interna o manual para liberar la informacion a los familiares tras confirmar el fallecimiento.

/* Rutas Frontend (Navegacion Vercel) */ --> Rutas que se observaran en la URL del despliegue

- / --> Sera la ruta del landing page que sera informativa.

- /login y /register --> Esta sera la ruta para el acceso a la pagina Web, ya bien sea logueandose con usuario existente o creando uno nuevo.

- /dashboard --> Este sera el resumen del estado del "Interruptor de hombre muerto".

- /vault --> Este sera el "Baul" donde se gestionan las contraseñas y suscripciones a eliminar.

- /contacts --> Este sera el apartado de gestion de las personas que recibiran la informacion en caso de confirmarse su fallecimiento.


Librerias DB:

- sqlalchemy -> El ORM.

- psycopg2-binary -> El driver para conectar con PostgreSQL.

- pydantic-settings -> Para gestionar las variables de entorno de Railway de forma segura.  