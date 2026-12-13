package ec.edu.espe.order.it;

import ec.edu.espe.order.security.Actor;
import org.junit.jupiter.api.Test;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;

import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

/**
 * #15 · TAM-02, REP-03, EOP-04: con la cuenta de la aplicación (order_app) no
 * se pueden crear pedidos sin sello, alterar detalles, borrar filas, tocar la
 * auditoría, quitar triggers ni leer la clave. La base no cambia.
 */
class OrderDbConstraintsIT extends AbstractOrderIT {

    private static void rechazado(String sql, String esperado, Object... args) {
        JdbcTemplate app = app();
        assertSinCambios(() -> {
            DataAccessException error = assertThrows(DataAccessException.class, () -> app.update(sql, args), sql);
            String mensaje = String.valueOf(error.getMostSpecificCause().getMessage());
            assertTrue(mensaje.contains(esperado), sql + " → " + mensaje);
        });
    }

    @Test
    void insertWithoutSealIsRejected() {
        rechazado("INSERT INTO orders (id, user_id, created_at, updated_at) "
                + "VALUES (UUID_TO_BIN(UUID()), UUID_TO_BIN(UUID()), NOW(), NOW())", "sello de integridad");
    }

    @Test
    void orderItemsAreImmutable() {
        String id = crearPedido(sesion(UUID.randomUUID(), Actor.CLIENTE), productoNuevo(), 1);
        rechazado("UPDATE order_items SET unit_price = 0.01 WHERE order_id = UUID_TO_BIN(?)", "inmutable", id);
    }

    @Test
    void appAccountCannotDeleteAuditDropTriggersOrReadTheKey() {
        crearPedido(sesion(UUID.randomUUID(), Actor.CLIENTE), productoNuevo(), 1);
        rechazado("DELETE FROM orders", "command denied");
        rechazado("DELETE FROM order_audit", "command denied");
        rechazado("UPDATE order_audit SET detail = 'x'", "command denied");
        rechazado("DROP TRIGGER trg_orders_before_insert", "denied");
        JdbcTemplate app = app();
        DataAccessException error = assertThrows(DataAccessException.class,
                () -> app.queryForList("SELECT * FROM order_integrity_key"));
        assertTrue(String.valueOf(error.getMostSpecificCause().getMessage()).contains("command denied"));
        assertTrue(contar("SELECT COUNT(*) FROM information_schema.TRIGGERS WHERE TRIGGER_NAME = 'trg_orders_before_insert'") == 1);
    }
}
