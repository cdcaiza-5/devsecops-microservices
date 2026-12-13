package ec.edu.espe.order.it;

import ec.edu.espe.order.security.Actor;
import org.junit.jupiter.api.Test;

import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

/** #18 · DOS-02: el tamaño de página está acotado a 100. */
class OrderQueryIT extends AbstractOrderIT {

    @Test
    void pageSizeIsCappedAt100() {
        String operator = sesion(UUID.randomUUID(), Actor.OPERADOR);
        crearPedido(sesion(UUID.randomUUID(), Actor.CLIENTE), productoNuevo(), 1);

        Respuesta r = consultar("/api/v1/orders?size=100000", operator);
        assertEquals(200, r.status(), r.body());
        int size = json(r.body(), "$.page.size");
        int content = json(r.body(), "$.content.length()");
        assertEquals(100, size);
        assertTrue(content <= 100);
    }
}
