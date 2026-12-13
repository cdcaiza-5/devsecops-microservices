package ec.edu.espe.order.it;

import ec.edu.espe.order.security.Actor;
import org.junit.jupiter.api.Test;

import java.math.BigDecimal;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

/** #15 · TAM-01: precio y total salen de product_db; los del cliente se ignoran. */
class OrderCreationIT extends AbstractOrderIT {

    @Test
    void priceAndTotalComeFromProductDbNotFromClient() {
        String token = sesion(UUID.randomUUID(), Actor.CLIENTE);
        UUID productId = productoNuevo(); // 25.50 en product_db

        Respuesta r = post("/api/v1/orders", token, """
                {"total":0.01,"items":[{"productId":"%s","quantity":2,"unitPrice":0.01}]}""".formatted(productId));

        assertEquals(201, r.status(), r.body());
        String id = json(r.body(), "$.id");
        assertEquals(0, new BigDecimal("51.00").compareTo(root().queryForObject(
                "SELECT total FROM orders WHERE id = UUID_TO_BIN(?)", BigDecimal.class, id)));
        assertEquals(0, new BigDecimal("25.50").compareTo(root().queryForObject(
                "SELECT unit_price FROM order_items WHERE order_id = UUID_TO_BIN(?)", BigDecimal.class, id)));
        assertEquals("PENDING", estadoEnBd(id));
    }
}
