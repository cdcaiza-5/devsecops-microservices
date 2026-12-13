package ec.edu.espe.order.it;

import ec.edu.espe.order.security.Actor;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.springframework.boot.test.system.CapturedOutput;
import org.springframework.boot.test.system.OutputCaptureExtension;

import java.util.Map;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

/** #18 · REP-01, REP-02, INF-02: auditoría con usuario y request id; logs sin tokens. */
@ExtendWith(OutputCaptureExtension.class)
class OrderAuditIT extends AbstractOrderIT {

    private static Map<String, Object> ultimaAuditoria(String orderId) {
        return root().queryForMap("""
                SELECT operation, detail, BIN_TO_UUID(app_user_id) AS app_user_id, request_id
                FROM order_audit WHERE order_id = UUID_TO_BIN(?) ORDER BY id DESC LIMIT 1""", orderId);
    }

    @Test
    void creationIsAuditedWithUserAndRequestIdAndLogsHaveNoTokens(CapturedOutput output) {
        UUID clientId = UUID.randomUUID();
        String jwt = "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJhdWRpdCJ9.firma-de-prueba";
        sesionConToken(jwt, clientId, Actor.CLIENTE);

        Respuesta r = llamar("POST", "/api/v1/orders", jwt, """
                {"items":[{"productId":"%s","quantity":1}]}""".formatted(productoNuevo()),
                Map.of("X-Request-Id", "it-audit-001"));
        assertEquals(201, r.status(), r.body());
        String id = json(r.body(), "$.id");

        Map<String, Object> audit = ultimaAuditoria(id);
        assertEquals("INSERT", audit.get("operation"));
        assertEquals(clientId.toString(), audit.get("app_user_id"));
        assertEquals("it-audit-001", audit.get("request_id"));

        assertTrue(output.getAll().contains(id), "El log debe registrar el orderId");
        assertTrue(output.getAll().contains("it-audit-001"), "El log debe registrar el requestId");
        assertFalse(output.getAll().contains("eyJ"), "El log no debe contener el JWT");
        assertFalse(output.getAll().contains("Bearer "), "El log no debe contener la cabecera Authorization");
    }

    @Test
    void statusChangeAndDeletionAreAuditedWithTheOperator() {
        String id = crearPedido(sesion(UUID.randomUUID(), Actor.CLIENTE), productoNuevo(), 1);
        UUID operatorId = UUID.randomUUID();
        assertEquals(200, cambiarEstado(id, sesion(operatorId, Actor.OPERADOR), "CONFIRMED").status());

        Map<String, Object> update = ultimaAuditoria(id);
        assertEquals("UPDATE", update.get("operation"));
        assertEquals("status=PENDING->CONFIRMED", update.get("detail"));
        assertEquals(operatorId.toString(), update.get("app_user_id"));

        UUID adminId = UUID.randomUUID();
        assertEquals(204, llamar("DELETE", "/api/v1/orders/" + id, sesion(adminId, Actor.ADMIN), null).status());
        Map<String, Object> deletion = ultimaAuditoria(id);
        assertTrue(String.valueOf(deletion.get("detail")).contains("(eliminado)"), deletion.toString());
        assertEquals(adminId.toString(), deletion.get("app_user_id"));
    }
}
