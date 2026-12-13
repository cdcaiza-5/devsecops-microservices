package ec.edu.espe.order.it;

import ec.edu.espe.order.security.Actor;
import org.junit.jupiter.api.Test;

import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

/** #18 · TAM-03, INF-01, DOS-04: entradas inválidas, errores sin detalles internos y cuota. */
class OrderValidationIT extends AbstractOrderIT {

    @Test
    void invalidItemsAreRejectedWithoutChanges() {
        String token = sesion(UUID.randomUUID(), Actor.CLIENTE);
        UUID p = productoNuevo();
        assertSinCambios(() -> {
            assertEquals(400, post("/api/v1/orders", token, "{\"items\":[]}").status(), "lista vacía");
            assertEquals(400, post("/api/v1/orders", token, """
                    {"items":[{"productId":"%s","quantity":0}]}""".formatted(p)).status(), "cantidad 0");
            assertEquals(400, post("/api/v1/orders", token, """
                    {"items":[{"productId":"%s","quantity":101}]}""".formatted(p)).status(), "cantidad 101");
            assertEquals(409, post("/api/v1/orders", token, """
                    {"items":[{"productId":"%s","quantity":1},{"productId":"%s","quantity":1}]}""".formatted(p, p)).status(), "producto repetido");
            assertEquals(400, post("/api/v1/orders", token, """
                    {"items":[{"productId":"no-es-uuid","quantity":1}]}""").status(), "UUID inválido");
        });
    }

    @Test
    void malformedJsonGetsAGenericError() {
        String token = sesion(UUID.randomUUID(), Actor.CLIENTE);
        Respuesta r = post("/api/v1/orders", token, "{\"items\": [");
        assertEquals(400, r.status());
        for (String leak : new String[]{"SQL", "Exception", "order_items", "orders.", "at ec.edu"}) {
            assertFalse(r.body().contains(leak), "La respuesta no debe contener «" + leak + "»: " + r.body());
        }
    }

    @Test
    void sqlInObservationsIsStoredAsText() {
        String token = sesion(UUID.randomUUID(), Actor.CLIENTE);
        String text = "'; DROP TABLE orders;--";
        Respuesta r = post("/api/v1/orders", token, """
                {"observations":"%s","items":[{"productId":"%s","quantity":1}]}""".formatted(text, productoNuevo()));
        assertEquals(201, r.status(), r.body());
        String id = json(r.body(), "$.id");
        assertEquals(text, root().queryForObject(
                "SELECT observations FROM orders WHERE id = UUID_TO_BIN(?)", String.class, id));
    }

    @Test
    void sixthPendingOrderIs429() {
        String token = sesion(UUID.randomUUID(), Actor.CLIENTE);
        UUID p = productoNuevo();
        for (int i = 0; i < 5; i++) crearPedido(token, p, 1);
        assertSinCambios(() -> assertEquals(429, post("/api/v1/orders", token, """
                {"items":[{"productId":"%s","quantity":1}]}""".formatted(p)).status()));
    }
}
