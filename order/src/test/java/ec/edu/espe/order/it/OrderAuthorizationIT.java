package ec.edu.espe.order.it;

import ec.edu.espe.order.security.Actor;
import org.junit.jupiter.api.Test;
import org.springframework.http.HttpHeaders;

import java.util.UUID;

import static com.github.tomakehurst.wiremock.client.WireMock.*;
import static org.junit.jupiter.api.Assertions.*;

/** #17 · SPO-01, SPO-03, SPO-04, INF-04, EOP-01..03: autenticación, roles y propiedad. */
class OrderAuthorizationIT extends AbstractOrderIT {

    private static final String BODY = """
            {"items":[{"productId":"%s","quantity":1}]}""";

    @Test
    void missingMalformedOrRevokedTokenIs401() {
        UUID productId = productoNuevo();
        assertSinCambios(() -> {
            assertEquals(401, post("/api/v1/orders", null, BODY.formatted(productId)).status());
            assertEquals(401, post("/api/v1/orders", "no-es-un-jwt", BODY.formatted(productId)).status());
        });
        String revoked = "it.revocado.firma";
        SERVICES.stubFor(get(urlEqualTo("/api/v1/auth/me"))
                .withHeader(HttpHeaders.AUTHORIZATION, equalTo("Bearer " + revoked))
                .willReturn(aResponse().withStatus(401)));
        assertSinCambios(() -> assertEquals(401, post("/api/v1/orders", revoked, BODY.formatted(productId)).status()));
    }

    @Test
    void clientCannotOrderForAnotherUserNorListAllOrders() {
        String client = sesion(UUID.randomUUID(), Actor.CLIENTE);
        UUID productId = productoNuevo();
        assertSinCambios(() -> assertEquals(403, post("/api/v1/orders", client, """
                {"userId":"%s","items":[{"productId":"%s","quantity":1}]}""".formatted(UUID.randomUUID(), productId)).status()));
        assertEquals(403, consultar("/api/v1/orders", client).status());
    }

    @Test
    void anotherClientsOrderIs404ForReadAndCancel() {
        String owner = sesion(UUID.randomUUID(), Actor.CLIENTE);
        String other = sesion(UUID.randomUUID(), Actor.CLIENTE);
        String id = crearPedido(owner, productoNuevo(), 1);

        assertEquals(404, consultar("/api/v1/orders/" + id, other).status());
        assertEquals(404, consultar("/api/v1/orders/" + UUID.randomUUID(), other).status());
        assertSinCambios(() -> assertEquals(404, cambiarEstado(id, other, "CANCELLED").status()));
        assertEquals("PENDING", estadoEnBd(id));
    }

    @Test
    void onlyAdminDeletes() {
        String id = crearPedido(sesion(UUID.randomUUID(), Actor.CLIENTE), productoNuevo(), 1);
        for (String role : new String[]{Actor.CLIENTE, Actor.OPERADOR}) {
            String token = sesion(UUID.randomUUID(), role);
            assertSinCambios(() -> assertEquals(403, llamar("DELETE", "/api/v1/orders/" + id, token, null).status()));
        }
        assertEquals(0, contar("SELECT COUNT(*) FROM orders WHERE id = UUID_TO_BIN(?) AND deleted_at IS NOT NULL", id));
    }

    @Test
    void operatorCannotConfirmTheirOwnOrder() {
        UUID self = UUID.randomUUID();
        String operatorClient = sesion(self, Actor.CLIENTE, Actor.OPERADOR);
        // El personal debe indicar el usuario del pedido; aquí es él mismo.
        Respuesta created = post("/api/v1/orders", operatorClient, """
                {"userId":"%s","items":[{"productId":"%s","quantity":1}]}""".formatted(self, productoNuevo()));
        assertEquals(201, created.status(), created.body());
        String id = json(created.body(), "$.id");

        assertSinCambios(() -> assertEquals(403, cambiarEstado(id, operatorClient, "CONFIRMED").status()));
        assertEquals("PENDING", estadoEnBd(id));
    }
}
