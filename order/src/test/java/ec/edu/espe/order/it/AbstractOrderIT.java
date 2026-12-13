package ec.edu.espe.order.it;

import com.github.tomakehurst.wiremock.WireMockServer;
import com.jayway.jsonpath.JsonPath;
import org.junit.jupiter.api.BeforeEach;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.web.server.LocalServerPort;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.datasource.DriverManagerDataSource;
import org.springframework.test.context.DynamicPropertyRegistry;
import org.springframework.test.context.DynamicPropertySource;
import org.springframework.web.client.RestClient;
import org.testcontainers.mysql.MySQLContainer;
import org.testcontainers.utility.MountableFile;

import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.UUID;
import java.util.stream.Collectors;

import static com.github.tomakehurst.wiremock.client.WireMock.*;
import static com.github.tomakehurst.wiremock.core.WireMockConfiguration.options;
import static org.junit.jupiter.api.Assertions.assertEquals;

/**
 * Base de las pruebas de integración de orders-service.
 *
 * <ul>
 *   <li>MySQL 8.4 real (Testcontainers) inicializado con {@code db/init}: mismos
 *       triggers, sellos y privilegios que en Compose. La aplicación se conecta
 *       con la cuenta limitada {@code order_app}.</li>
 *   <li>users-service y product-service simulados con WireMock.</li>
 *   <li>{@link #assertSinCambios(Runnable)} comprueba que una operación
 *       rechazada no dejó rastro en la base.</li>
 * </ul>
 *
 * El contenedor y WireMock se comparten entre clases: cada prueba debe crear
 * sus propios datos y comparar diferencias, no asumir una base vacía.
 */
// src/test/resources/application.yaml sustituye al de main en las pruebas: aquí
// se repiten los ajustes de producción que estas pruebas verifican (logs JSON
// con MDC y enmascaramiento, tope de paginación, zona horaria).
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT, properties = {
        "logging.structured.format.console=logstash",
        "logging.structured.json.customizer=ec.edu.espe.order.logging.SensitiveDataJsonCustomizer",
        "spring.data.web.pageable.default-page-size=20",
        "spring.data.web.pageable.max-page-size=100",
        "spring.jpa.open-in-view=false",
        "spring.jpa.properties.hibernate.jdbc.time_zone=UTC"
})
public abstract class AbstractOrderIT {

    protected static final String INTEGRITY_KEY =
            "000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f";

    /** Tablas cuyo estado se compara en {@link #assertSinCambios(Runnable)}. */
    private static final String[] TABLES = {"orders", "order_items", "order_audit", "order_email_confirmations"};

    protected static final MySQLContainer MYSQL = new MySQLContainer("mysql:8.4")
            .withDatabaseName("order_db")
            .withUsername("order_app")
            .withPassword("order_app_it")
            .withEnv("ORDER_INTEGRITY_KEY", INTEGRITY_KEY)
            .withEnv("ORDER_DB_READER_PASSWORD", "order_reader_it")
            .withCopyFileToContainer(MountableFile.forHostPath("db/init/"), "/docker-entrypoint-initdb.d/");

    protected static final WireMockServer SERVICES = new WireMockServer(options().dynamicPort());

    static {
        MYSQL.start();
        SERVICES.start();
    }

    @DynamicPropertySource
    static void properties(DynamicPropertyRegistry registry) {
        registry.add("spring.datasource.url", MYSQL::getJdbcUrl);
        registry.add("spring.datasource.username", MYSQL::getUsername);
        registry.add("spring.datasource.password", MYSQL::getPassword);
        registry.add("spring.jpa.hibernate.ddl-auto", () -> "validate");
        registry.add("secureshop.integrity-key", () -> INTEGRITY_KEY);
        registry.add("secureshop.users-service-url", SERVICES::baseUrl);
        registry.add("secureshop.products-service-url", SERVICES::baseUrl);
    }

    @LocalServerPort
    private int port;

    @BeforeEach
    void resetServices() {
        SERVICES.resetAll();
    }

    // ------------------------------------------------------------------
    // Servicios simulados
    // ------------------------------------------------------------------

    /**
     * Sesión válida en users-service; devuelve el token a enviar. Tiene forma
     * de JWT (tres partes) porque orders-service rechaza otros formatos antes
     * de consultar users-service.
     */
    protected String sesion(UUID userId, String... roles) {
        return sesionConToken("it." + userId.toString().replace("-", "") + ".firma", userId, roles);
    }

    /** Igual que {@link #sesion}, con un token concreto (por ejemplo, uno que empiece por «eyJ»). */
    protected String sesionConToken(String token, UUID userId, String... roles) {
        String json = """
                {"userId":"%s","username":"user-%s","roles":[%s]}"""
                .formatted(userId, userId.toString().substring(0, 8),
                        Arrays.stream(roles).map(r -> "\"" + r + "\"").collect(Collectors.joining(",")));
        SERVICES.stubFor(get(urlEqualTo("/api/v1/auth/me"))
                .withHeader(HttpHeaders.AUTHORIZATION, equalTo("Bearer " + token))
                .willReturn(okJson(json)));
        return token;
    }

    /** Usuario consultado por el personal al crear un pedido a nombre de otro. */
    protected void usuario(UUID id, boolean activo) {
        SERVICES.stubFor(get(urlEqualTo("/api/v1/users/" + id)).willReturn(okJson("""
                {"id":"%s","username":"cliente","nombres":"Ana","apellidos":"Pérez","estado":%s}"""
                .formatted(id, activo))));
    }

    /** Producto activo con el precio y stock indicados. */
    protected void producto(UUID id, String sku, String nombre, String precio, int stock) {
        SERVICES.stubFor(get(urlEqualTo("/api/v1/products/" + id)).willReturn(okJson("""
                {"id":"%s","sku":"%s","nombre":"%s","precio_venta":"%s","stock":%d,"estado":true,"fecha_eliminacion":null}"""
                .formatted(id, sku, nombre, precio, stock))));
    }

    /** Producto nuevo y activo (25.50, stock 10); devuelve su id. */
    protected UUID productoNuevo() {
        UUID id = UUID.randomUUID();
        producto(id, "IT-" + id.toString().substring(0, 8), "Producto de prueba", "25.50", 10);
        return id;
    }

    /** Crea un pedido por la API y devuelve su id; falla si no responde 201. */
    protected String crearPedido(String token, UUID productId, int cantidad) {
        Respuesta r = post("/api/v1/orders", token, """
                {"items":[{"productId":"%s","quantity":%d}]}""".formatted(productId, cantidad));
        assertEquals(201, r.status(), r.body());
        return json(r.body(), "$.id");
    }

    /** Respuesta arbitraria de product-service para un producto (errores, JSON alterado...). */
    protected void productoResponde(UUID id, int status, String body) {
        SERVICES.stubFor(get(urlEqualTo("/api/v1/products/" + id))
                .willReturn(aResponse().withStatus(status)
                        .withHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                        .withBody(body)));
    }

    // ------------------------------------------------------------------
    // Llamadas HTTP a orders-service
    // ------------------------------------------------------------------

    protected record Respuesta(int status, String body) {
    }

    protected Respuesta llamar(String method, String path, String token, String jsonBody) {
        return llamar(method, path, token, jsonBody, Map.of());
    }

    protected Respuesta llamar(String method, String path, String token, String jsonBody, Map<String, String> headers) {
        RestClient.RequestBodySpec request = RestClient.create("http://localhost:" + port)
                .method(org.springframework.http.HttpMethod.valueOf(method))
                .uri(path)
                .accept(MediaType.APPLICATION_JSON);
        headers.forEach(request::header);
        if (token != null) request.header(HttpHeaders.AUTHORIZATION, "Bearer " + token);
        if (jsonBody != null) request.contentType(MediaType.APPLICATION_JSON).body(jsonBody);
        return request.exchange((req, res) -> new Respuesta(res.getStatusCode().value(),
                new String(res.getBody().readAllBytes(), StandardCharsets.UTF_8)));
    }

    protected Respuesta post(String path, String token, String jsonBody) {
        return llamar("POST", path, token, jsonBody);
    }

    protected Respuesta consultar(String path, String token) {
        return llamar("GET", path, token, null);
    }

    protected Respuesta cambiarEstado(String orderId, String token, String estado) {
        return llamar("PATCH", "/api/v1/orders/" + orderId + "/status", token, """
                {"status":"%s"}""".formatted(estado));
    }

    /** Lee un valor del JSON de una respuesta (JsonPath). */
    protected static <T> T json(String body, String path) {
        return JsonPath.read(body, path);
    }

    /** Ejecuta un COUNT(*) como root. */
    protected static int contar(String sql, Object... args) {
        return root().queryForObject(sql, Integer.class, args);
    }

    /** Estado de un pedido leído directamente de order_db. */
    protected static String estadoEnBd(String orderId) {
        return root().queryForObject("SELECT status FROM orders WHERE id = UUID_TO_BIN(?)", String.class, orderId);
    }

    // ------------------------------------------------------------------
    // Estado de la base
    // ------------------------------------------------------------------

    /** Acceso como root: lee todo, sin depender de los privilegios de order_app. */
    protected static JdbcTemplate root() {
        return new JdbcTemplate(new DriverManagerDataSource(MYSQL.getJdbcUrl(), "root", MYSQL.getPassword()));
    }

    /** Acceso con la cuenta de la aplicación, para probar restricciones directas en BD. */
    protected static JdbcTemplate app() {
        return new JdbcTemplate(new DriverManagerDataSource(MYSQL.getJdbcUrl(), MYSQL.getUsername(), MYSQL.getPassword()));
    }

    /** Filas y CHECKSUM TABLE de cada tabla de pedidos. */
    protected static Map<String, String> estadoBd() {
        JdbcTemplate jdbc = root();
        Map<String, String> estado = new LinkedHashMap<>();
        for (String table : TABLES) {
            Long rows = jdbc.queryForObject("SELECT COUNT(*) FROM " + table, Long.class);
            Object checksum = jdbc.queryForMap("CHECKSUM TABLE " + table).get("Checksum");
            estado.put(table, rows + " filas, checksum " + checksum);
        }
        return estado;
    }

    /** Ejecuta la acción y falla si cambió alguna tabla de pedidos. */
    protected static void assertSinCambios(Runnable accion) {
        Map<String, String> antes = estadoBd();
        accion.run();
        assertEquals(antes, estadoBd(), "La operación rechazada modificó la base de datos");
    }
}
