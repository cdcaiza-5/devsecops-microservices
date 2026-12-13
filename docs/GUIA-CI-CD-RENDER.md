# Despliegue de SecureShop en Render

Esta guía cubre únicamente el despliegue de SecureShop en Render. Para el
flujo de integración continua, protección de ramas y controles automatizados
en GitHub Actions (`feature/* → dev → test → main`), consulta
[`docs/PIPELINE.md`](PIPELINE.md) y
[`docs/PROTECCION_RAMAS.md`](PROTECCION_RAMAS.md).

## 1. Preparar el entorno en Render

Abre **New → Blueprint** en Render y selecciona
`cdcaiza-5/devsecops-microservices` mediante la conexión de GitHub. Usa la
rama `main` y el archivo `render.yaml` de la raíz. Una vez conectado, Render
despliega únicamente los cambios que alcanzan `main` tras superar los
controles de GitHub Actions; las ramas de los pull requests se ignoran
([Despliegues y comprobaciones de CI en Render](https://render.com/docs/deploys#integrating-with-ci)).

El Blueprint declara cuatro instancias Starter y dos bases Render Postgres
de pago en Oregón. Revisa el importe antes de aplicar. Productos y pedidos
se ejecutan en la red privada
([Blueprints de Render](https://render.com/docs/infrastructure-as-code)).

Pedidos necesita una instancia MySQL accesible desde Render, una base de
datos existente y un usuario con permisos sobre esa base. Usa la
configuración TLS que indique el proveedor. Los volúmenes de Docker Compose
de tu PC no se copian al entorno de Render.

## 2. Configurar las variables

Introduce los valores en el panel de Render. En las URL, reemplaza los
dominios de ejemplo por los dominios que Render asigne a tus servicios o
por tus dominios personalizados.

| Servicio | Variable | Valor |
| --- | --- | --- |
| Frontend | `NEXT_PUBLIC_USERS_API_URL` | `https://secure-shop-users.onrender.com/api/v1` |
| Usuarios | `CORS_ORIGINS`, `AUTH_FRONTEND_URL` | `https://secure-shop-frontend.onrender.com`, sin barra final, en cada variable |
| Usuarios | `GOOGLE_REDIRECT_URI` | `https://secure-shop-users.onrender.com/api/v1/auth/google/callback` |
| Usuarios | `TRUST_PROXY` | `uniquelocal` (confía solo en proxies conectados desde redes privadas de Render) |
| Usuarios | `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | Credenciales del cliente OAuth para el entorno desplegado |
| Usuarios | `GMAIL_SENDER_EMAIL`, `GMAIL_REFRESH_TOKEN` | Correo remitente y token autorizado para enviar con Gmail |
| Productos | `USER_SERVICE_URL` | `https://secure-shop-users.onrender.com`, sin el sufijo `/api/v1` |
| Productos | `PRODUCT_INTEGRITY_KEY` | Secreto base64 generado con `openssl rand -base64 32`; nunca se guarda en la base de datos |
| Pedidos | `SPRING_DATASOURCE_URL` | Por ejemplo, `jdbc:mysql://HOST:3306/order_db?sslMode=VERIFY_IDENTITY`, según el proveedor |
| Pedidos | `SPRING_DATASOURCE_USERNAME`, `SPRING_DATASOURCE_PASSWORD` | Usuario y contraseña de MySQL |

Agrega la misma URL de callback a los URI de redirección autorizados del
cliente en Google Cloud. El token de Gmail debe corresponder a la cuenta
remitente y al cliente OAuth configurado. El Blueprint activa MFA por
correo, genera `JWT_SECRET` y conecta los servicios a sus bases PostgreSQL.
El primer despliegue de usuarios crea el rol `CLIENTE` para habilitar el
registro.

Antes de desplegar esta versión de Product Service, ejecuta una vez
`python -m app.db.bootstrap` como una tarea de migración separada contra la
base de productos. Usa credenciales administrativas temporales para crear
`product_bootstrap` y reducir la cuenta runtime; no agregues la contraseña
de bootstrap al entorno persistente del servicio web. Para una base
heredada con productos sin firma, revisa primero sus datos y habilita
`PRODUCT_HMAC_TRUST_EXISTING=true` solo durante esa ejecución. El proceso
preserva los valores existentes y falla si encuentra una firma inválida.
Después configura el servicio web con `product_app` y
`PRODUCT_INTEGRITY_KEY`.

Si corriges `NEXT_PUBLIC_USERS_API_URL` tras el primer despliegue,
selecciona **Save, rebuild, and deploy** para reconstruir el frontend con
la URL corregida
([Variables de Docker en Render](https://render.com/docs/docker#environment-variable-translation)).

## 3. Promover y verificar un despliegue

La rama `main` está protegida y no admite push directo. Todo cambio llega a
producción siguiendo el flujo obligatorio `feature/* → dev → test → main`
mediante Pull Requests aprobados por `PR Pipeline`.

1. Tras fusionar `test → main`, comprueba en
   [Actions de `devsecops-microservices`](https://github.com/cdcaiza-5/devsecops-microservices/actions)
   que el workflow **Post-merge** complete sus controles y publique el
   release en GitHub.
2. En Render, entra a **Events** del servicio actualizado y verifica que el
   despliegue quede **Live** con el mismo commit. Si el primer despliegue
   quedó pendiente, revisa primero las variables y la conexión con GitHub.
3. Abre la URL pública del frontend en `/auth/login` y comprueba el cambio.
   Para validar la configuración de correo, regístrate con un buzón de
   prueba y completa el inicio de sesión con el código recibido.
