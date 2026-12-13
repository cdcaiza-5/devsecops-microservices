package ec.edu.espe.order.it;

import ec.edu.espe.order.confirmation.OrderConfirmationService;
import ec.edu.espe.order.entity.Order;
import ec.edu.espe.order.security.Actor;
import org.junit.jupiter.api.Test;
import org.springframework.test.context.bean.override.mockito.MockitoBean;

import java.util.UUID;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.doThrow;

/** #15: si algo falla después de guardar la cabecera, no queda ninguna fila (ni de auditoría). */
class OrderRollbackIT extends AbstractOrderIT {

    @MockitoBean
    private OrderConfirmationService confirmations;

    @Test
    void failureAfterSavingHeaderRollsBackEverything() {
        doThrow(new IllegalStateException("fallo forzado")).when(confirmations).createPending(any(Order.class));
        String token = sesion(UUID.randomUUID(), Actor.CLIENTE);
        UUID productId = productoNuevo();

        assertSinCambios(() -> assertEquals(500, post("/api/v1/orders", token, """
                {"items":[{"productId":"%s","quantity":1}]}""".formatted(productId)).status()));
    }
}
