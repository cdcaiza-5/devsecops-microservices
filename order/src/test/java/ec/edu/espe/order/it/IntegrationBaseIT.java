package ec.edu.espe.order.it;

import ec.edu.espe.order.security.Actor;
import org.junit.jupiter.api.Test;

import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

/** Comprueba que la base de pruebas de integración funciona. */
class IntegrationBaseIT extends AbstractOrderIT {

    @Test
    void schemaLoadsWithTriggersAndIntegrityKey() {
        Integer triggers = root().queryForObject(
                "SELECT COUNT(*) FROM information_schema.TRIGGERS WHERE TRIGGER_SCHEMA = 'order_db'", Integer.class);
        assertTrue(triggers > 0, "db/init no creó los triggers");
        assertEquals(1, root().queryForObject("SELECT COUNT(*) FROM order_integrity_key", Integer.class));
    }

    @Test
    void requestWithoutTokenChangesNothing() {
        assertSinCambios(() -> assertEquals(401, post("/api/v1/orders", null, "{}").status()));
    }

    @Test
    void clientCreatesOrderThroughStubbedServices() {
        UUID clientId = UUID.randomUUID();
        UUID productId = UUID.randomUUID();
        String token = sesion(clientId, Actor.CLIENTE);
        producto(productId, "IT-001", "Teclado", "25.50", 10);
        int before = root().queryForObject("SELECT COUNT(*) FROM orders", Integer.class);

        Respuesta created = post("/api/v1/orders", token, """
                {"items":[{"productId":"%s","quantity":2}]}""".formatted(productId));

        assertEquals(201, created.status(), created.body());
        assertTrue(created.body().contains("51.00"), created.body());
        assertEquals(before + 1, root().queryForObject("SELECT COUNT(*) FROM orders", Integer.class));
    }
}
