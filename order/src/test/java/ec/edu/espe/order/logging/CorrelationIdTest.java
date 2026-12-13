package ec.edu.espe.order.logging;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

/** REP-01/02: el X-Request-Id recibido se conserva solo si es seguro. */
class CorrelationIdTest {

    @Test
    void keepsValidId() {
        assertEquals("abc-123_x.y", CorrelationId.resolve("abc-123_x.y"));
    }

    @Test
    void replacesMissingOrUnsafeId() {
        for (String received : new String[]{null, "", "a b", "line\nbreak", "x".repeat(65), "<script>"}) {
            String id = CorrelationId.resolve(received);
            assertNotEquals(received, id);
            assertEquals(36, id.length());
        }
    }
}
