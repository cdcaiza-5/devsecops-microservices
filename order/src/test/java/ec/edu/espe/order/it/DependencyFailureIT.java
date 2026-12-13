package ec.edu.espe.order.it;

import com.github.tomakehurst.wiremock.http.Fault;
import ec.edu.espe.order.security.Actor;
import org.junit.jupiter.api.Test;

import java.util.UUID;

import static com.github.tomakehurst.wiremock.client.WireMock.*;
import static org.junit.jupiter.api.Assertions.*;

/**
 * #16 · TAM-05, DOS-03: si product-service no existe, falla, tarda o responde
 * datos incoherentes, el pedido se rechaza y la base no cambia.
 */
class DependencyFailureIT extends AbstractOrderIT {

    private int crear(UUID productId) {
        String token = sesion(UUID.randomUUID(), Actor.CLIENTE);
        int[] status = new int[1];
        assertSinCambios(() -> status[0] = post("/api/v1/orders", token, """
                {"items":[{"productId":"%s","quantity":1}]}""".formatted(productId)).status());
        return status[0];
    }

    private static String productoJson(UUID id, String precio, int stock, boolean activo) {
        return """
                {"id":"%s","sku":"IT-1","nombre":"Teclado","precio_venta":%s,"stock":%d,"estado":%s,"fecha_eliminacion":null}"""
                .formatted(id, precio, stock, activo);
    }

    @Test
    void missingProductIs400() {
        UUID id = UUID.randomUUID();
        productoResponde(id, 404, "{\"detail\":\"Not found\"}");
        assertEquals(400, crear(id));
    }

    @Test
    void inactiveOrOutOfStockProductIs409() {
        UUID inactive = UUID.randomUUID();
        productoResponde(inactive, 200, productoJson(inactive, "\"25.50\"", 10, false));
        assertEquals(409, crear(inactive));

        UUID noStock = UUID.randomUUID();
        productoResponde(noStock, 200, productoJson(noStock, "\"25.50\"", 0, true));
        assertEquals(409, crear(noStock));
    }

    @Test
    void productServiceDownIs503() {
        UUID id = UUID.randomUUID();
        SERVICES.stubFor(get(urlEqualTo("/api/v1/products/" + id))
                .willReturn(aResponse().withFault(Fault.CONNECTION_RESET_BY_PEER)));
        assertEquals(503, crear(id));
    }

    @Test
    void slowProductServiceIs503WithinTheTimeout() {
        UUID id = UUID.randomUUID();
        SERVICES.stubFor(get(urlEqualTo("/api/v1/products/" + id))
                .willReturn(okJson(productoJson(id, "\"25.50\"", 10, true)).withFixedDelay(10_000)));
        long start = System.nanoTime();
        assertEquals(503, crear(id));
        assertTrue((System.nanoTime() - start) / 1_000_000 < 6_500, "Debe cortar a los 5 s de lectura");
    }

    @Test
    void tamperedResponsesAre503() {
        UUID otherId = UUID.randomUUID();
        productoResponde(otherId, 200, productoJson(UUID.randomUUID(), "\"25.50\"", 10, true));
        assertEquals(503, crear(otherId), "id distinto al solicitado");

        UUID negative = UUID.randomUUID();
        productoResponde(negative, 200, productoJson(negative, "\"-1.00\"", 10, true));
        assertEquals(503, crear(negative), "precio negativo");

        UUID noPrice = UUID.randomUUID();
        productoResponde(noPrice, 200, productoJson(noPrice, "null", 10, true));
        assertEquals(503, crear(noPrice), "sin precio");
    }
}
