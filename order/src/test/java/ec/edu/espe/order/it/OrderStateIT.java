package ec.edu.espe.order.it;

import ec.edu.espe.order.security.Actor;
import org.junit.jupiter.api.Test;

import java.util.List;
import java.util.UUID;
import java.util.concurrent.CompletableFuture;

import static org.junit.jupiter.api.Assertions.*;

/** #17 · TAM-04: máquina de estados y bloqueo optimista. */
class OrderStateIT extends AbstractOrderIT {

    @Test
    void closedOrderCannotGoBackToPending() {
        String id = crearPedido(sesion(UUID.randomUUID(), Actor.CLIENTE), productoNuevo(), 1);
        String operator = sesion(UUID.randomUUID(), Actor.OPERADOR);
        assertEquals(200, cambiarEstado(id, operator, "CONFIRMED").status());
        assertEquals(200, cambiarEstado(id, operator, "COMPLETED").status());

        assertSinCambios(() -> assertEquals(409, cambiarEstado(id, operator, "PENDING").status()));
        assertEquals("COMPLETED", estadoEnBd(id));
    }

    @Test
    void twoSimultaneousChangesOnTheSameVersionOnlyOneWins() {
        String id = crearPedido(sesion(UUID.randomUUID(), Actor.CLIENTE), productoNuevo(), 1);
        String operator = sesion(UUID.randomUUID(), Actor.OPERADOR);

        var first = CompletableFuture.supplyAsync(() -> cambiarEstado(id, operator, "CONFIRMED").status());
        var second = CompletableFuture.supplyAsync(() -> cambiarEstado(id, operator, "CONFIRMED").status());
        List<Integer> statuses = List.of(first.join(), second.join()).stream().sorted().toList();

        assertEquals(List.of(200, 409), statuses);
        assertEquals("CONFIRMED", estadoEnBd(id));
        assertEquals(1, contar("SELECT version FROM orders WHERE id = UUID_TO_BIN(?)", id));
    }
}
