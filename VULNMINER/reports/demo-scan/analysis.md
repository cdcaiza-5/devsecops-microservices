<!-- vulnminer-pr-comment -->
# VULNMINER — análisis de seguridad del PR

La solicitud/PR ha sido analizada.

**Resultado: bloqueado.** 13 hallazgo(s) bloquean el PR según la política «severity &gt;= medium».

| Métrica | Valor |
|---|---:|
| Microservicios | 5 |
| Archivos analizados | 14 |
| Hallazgos potenciales | 13 |
| OWASP 2025 demostradas | 6/10 |
| API 2023 demostradas | 4/10 |

OWASP Top 10:2025 evaluadas (6/10): A01:2025, A02:2025, A04:2025, A05:2025, A07:2025, A08:2025 | No evaluadas: A03:2025, A06:2025, A09:2025, A10:2025. OWASP API Security 2023 evaluadas (4/10): API10:2023, API2:2023, API7:2023, API8:2023 | No evaluadas: API1:2023, API3:2023, API4:2023, API5:2023, API6:2023, API9:2023. Las reglas directas pueden señalar otras categorías.

> Los hallazgos son candidatos: requieren verificación manual. La confianza no equivale a severidad.

### 1. `api-gateway` — `api-gateway/src/proxy.js:3`

- **Problema:** Posible falsificación de solicitudes del lado del servidor (SSRF). Posible control de acceso insuficiente sobre un recurso o una función.
- **OWASP Top 10:2025:** A01:2025
- **OWASP API 2023:** API7:2023
- **CWE:** CWE-918
- **Confianza del modelo:** 0.85
- **Severidad estimada:** high — Estimación didáctica por categorías API7:2023, A01:2025; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Solicitud saliente con destino variable observada

~~~text
const response = await fetch(req.query.target);
~~~

**Recomendación:** Restringir destinos salientes con allowlists y bloquear redes internas sensibles.; Aplicar autorización en servidor para cada recurso y normalizar rutas antes de usarlas.

### 2. `api-gateway` — `api-gateway/src/proxy.js:9`

- **Problema:** Posible control de acceso insuficiente sobre un recurso o una función.
- **OWASP Top 10:2025:** A01:2025
- **OWASP API 2023:** —
- **CWE:** CWE-915
- **Confianza del modelo:** 0.58
- **Severidad estimada:** high — Estimación didáctica por categorías A01:2025; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Asignación masiva desde propiedades de solicitud observada

~~~text
Object.assign(user, req.body);
~~~

**Recomendación:** Aplicar autorización en servidor para cada recurso y normalizar rutas antes de usarlas.

### 3. `auth-service` — `auth-service/src/auth.js:5`

- **Problema:** Posible autenticación incorrecta o verificación débil de tokens. Posible fallo de autenticación o de verificación de identidad.
- **OWASP Top 10:2025:** A07:2025
- **OWASP API 2023:** API2:2023
- **CWE:** CWE-798
- **Confianza del modelo:** 0.94
- **Severidad estimada:** high — Estimación didáctica por categorías API2:2023, A07:2025; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Credencial, secreto o clave potencialmente embebida en el código

~~~text
const JWT_SECRET = "super-secret-signing-key-2026";
~~~

**Recomendación:** Aplicar controles de autenticación robustos y verificar tokens y credenciales.; Usar autenticación estándar, verificación robusta de identidad y gestión segura de sesión.

### 4. `order-service` — `order-service/app/main.py:8`

- **Problema:** Posible consumo inseguro de APIs o servicios de terceros. Posible criptografía débil o gestión insegura de secretos.
- **OWASP Top 10:2025:** A04:2025
- **OWASP API 2023:** API10:2023
- **CWE:** CWE-295
- **Confianza del modelo:** 0.88
- **Severidad estimada:** high — Estimación didáctica por categorías API10:2023, A04:2025; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Validación de certificados TLS deshabilitada

~~~text
return requests.get(url, verify=False).json()
~~~

**Recomendación:** Validar respuestas de terceros y proteger la comunicación, formatos y límites.; Usar primitivas criptográficas modernas y gestionar secretos fuera del código.

### 5. `product-service` — `product-service/src/main/java/com/example/LegacyDao.java:10`

- **Problema:** Posible inyección de datos no confiables en consultas, comandos o plantillas.
- **OWASP Top 10:2025:** A05:2025
- **OWASP API 2023:** —
- **CWE:** CWE-89
- **Confianza del modelo:** 0.71
- **Severidad estimada:** high — Estimación didáctica por categorías A05:2025; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Concatenación de datos no confiables en una operación SQL

~~~text
ResultSet rows = statement.executeQuery("SELECT * FROM users WHERE id = '" + id + "'");
~~~

**Recomendación:** Validar entradas y preferir consultas parametrizadas, codificación de salida y APIs seguras.

### 6. `product-service` — `product-service/src/main/java/com/example/ProductController.java:19`

- **Problema:** Posible inyección de datos no confiables en consultas, comandos o plantillas.
- **OWASP Top 10:2025:** A05:2025
- **OWASP API 2023:** —
- **CWE:** CWE-89
- **Confianza del modelo:** 0.36
- **Severidad estimada:** high — Severidad fija de la regla «sql_concatenation»; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Consulta SQL construida concatenando una variable

~~~text
ResultSet rows = statement.executeQuery("SELECT * FROM products WHERE name = '" + name + "'");
~~~

**Recomendación:** Validar entradas y preferir consultas parametrizadas, codificación de salida y APIs seguras.

### 7. `user-service` — `user-service/app.py:9`

- **Problema:** Posible inyección de datos no confiables en consultas, comandos o plantillas.
- **OWASP Top 10:2025:** A05:2025
- **OWASP API 2023:** —
- **CWE:** CWE-89
- **Confianza del modelo:** 0.63
- **Severidad estimada:** high — Estimación didáctica por categorías A05:2025; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Concatenación de datos no confiables en una operación SQL

~~~text
query = "SELECT * FROM users WHERE id = " + user_id
~~~

**Recomendación:** Validar entradas y preferir consultas parametrizadas, codificación de salida y APIs seguras.

### 8. `user-service` — `user-service/app.py:14`

- **Problema:** Posible criptografía débil o gestión insegura de secretos.
- **OWASP Top 10:2025:** A04:2025
- **OWASP API 2023:** —
- **CWE:** CWE-327
- **Confianza del modelo:** 1.00
- **Severidad estimada:** high — Estimación didáctica por categorías A04:2025; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Algoritmo o modo criptográfico débil mencionado

~~~text
return hashlib.md5(password.encode()).hexdigest()
~~~

**Recomendación:** Usar primitivas criptográficas modernas y gestionar secretos fuera del código.

### 9. `product-service` — `product-service/Dockerfile:2`

- **Problema:** Posible configuración de seguridad incorrecta en la API. Posible configuración insegura en código, servicio o contenedor.
- **OWASP Top 10:2025:** A02:2025
- **OWASP API 2023:** API8:2023
- **CWE:** CWE-16
- **Confianza del modelo:** 0.88
- **Severidad estimada:** medium — Estimación didáctica por categorías API8:2023, A02:2025; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Configuración de depuración, CORS o exposición amplia observada

~~~text
USER root
~~~

**Recomendación:** Aplicar configuración segura y desactivar funcionalidades expuestas innecesarias.; Endurecer configuración, limitar orígenes y desactivar opciones de depuración en despliegues.

### 10. `product-service` — `product-service/src/main/resources/application.yml:5`

- **Problema:** Posible configuración de seguridad incorrecta en la API. Posible configuración insegura en código, servicio o contenedor.
- **OWASP Top 10:2025:** A02:2025
- **OWASP API 2023:** API8:2023
- **CWE:** CWE-16
- **Confianza del modelo:** 0.69
- **Severidad estimada:** medium — Estimación didáctica por categorías API8:2023, A02:2025; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Configuración de depuración, CORS o exposición amplia observada

~~~text
include: '*'
~~~

**Recomendación:** Aplicar configuración segura y desactivar funcionalidades expuestas innecesarias.; Endurecer configuración, limitar orígenes y desactivar opciones de depuración en despliegues.

### 11. `product-service` — `product-service/src/main/resources/application.yml:8`

- **Problema:** Posible configuración de seguridad incorrecta en la API. Posible configuración insegura en código, servicio o contenedor.
- **OWASP Top 10:2025:** A02:2025
- **OWASP API 2023:** API8:2023
- **CWE:** CWE-16
- **Confianza del modelo:** 0.93
- **Severidad estimada:** medium — Estimación didáctica por categorías API8:2023, A02:2025; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Configuración de depuración, CORS o exposición amplia observada

~~~text
include-stacktrace: always
~~~

**Recomendación:** Aplicar configuración segura y desactivar funcionalidades expuestas innecesarias.; Endurecer configuración, limitar orígenes y desactivar opciones de depuración en despliegues.

### 12. `user-service` — `user-service/app.py:5`

- **Problema:** Posible configuración de seguridad incorrecta en la API. Posible configuración insegura en código, servicio o contenedor.
- **OWASP Top 10:2025:** A02:2025
- **OWASP API 2023:** API8:2023
- **CWE:** CWE-16
- **Confianza del modelo:** 0.90
- **Severidad estimada:** medium — Estimación didáctica por categorías API8:2023, A02:2025; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Configuración de depuración, CORS o exposición amplia observada

~~~text
DEBUG = True
~~~

**Recomendación:** Aplicar configuración segura y desactivar funcionalidades expuestas innecesarias.; Endurecer configuración, limitar orígenes y desactivar opciones de depuración en despliegues.

### 13. `user-service` — `user-service/app.py:18`

- **Problema:** Posible fallo de integridad de datos, artefactos o deserialización.
- **OWASP Top 10:2025:** A08:2025
- **OWASP API 2023:** —
- **CWE:** CWE-502
- **Confianza del modelo:** 0.96
- **Severidad estimada:** medium — Estimación didáctica por categorías A08:2025; no es CVSS ni la probabilidad del modelo.
- **Estado:** requires_manual_review
- **Bloquea el PR:** sí

**Evidencia:** Deserialización de datos no confiables potencialmente riesgosa

~~~text
return pickle.loads(payload)
~~~

**Recomendación:** Validar integridad y confianza de datos, artefactos y resultados de deserialización.
