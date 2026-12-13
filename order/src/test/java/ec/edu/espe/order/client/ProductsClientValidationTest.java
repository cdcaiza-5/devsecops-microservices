package ec.edu.espe.order.client;

import ec.edu.espe.order.client.ProductsClient.Product;
import ec.edu.espe.order.client.ProductsClient.ProductPayload;
import ec.edu.espe.order.exception.BussinessException;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.NullAndEmptySource;
import org.junit.jupiter.params.provider.ValueSource;
import org.springframework.http.HttpStatus;

import java.math.BigDecimal;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

/** TAM-05: la respuesta de product-service se valida antes de copiarla al pedido. */
class ProductsClientValidationTest {

    private static final UUID ID = UUID.fromString("33333333-3333-3333-3333-333333333333");

    private static ProductPayload payload(UUID id, String sku, String name, String price, Integer stock) {
        return new ProductPayload(id, sku, name, price, stock, true, null);
    }

    private static void assertRejected(ProductPayload payload) {
        BussinessException error = assertThrows(BussinessException.class,
                () -> ProductsClient.toProduct(ID, payload));
        assertEquals(HttpStatus.SERVICE_UNAVAILABLE, error.getStatus());
    }

    @Test
    void acceptsCoherentProduct() {
        Product product = ProductsClient.toProduct(ID, payload(ID, "PROD-001", "Teclado", "25.5", 4));
        assertEquals(ID, product.id());
        assertEquals(new BigDecimal("25.50"), product.price());
        assertEquals(4, product.stock());
        assertTrue(product.active());
    }

    @Test
    void marksDeletedProductAsInactive() {
        ProductPayload deleted = new ProductPayload(ID, "PROD-001", "Teclado", "25.50", 4, true, "2026-01-01T00:00:00Z");
        assertFalse(ProductsClient.toProduct(ID, deleted).active());
    }

    @Test
    void rejectsEmptyBody() {
        assertRejected(null);
    }

    @Test
    void rejectsProductWithAnotherId() {
        assertRejected(payload(UUID.randomUUID(), "PROD-001", "Teclado", "25.50", 4));
    }

    @Test
    void rejectsMissingId() {
        assertRejected(payload(null, "PROD-001", "Teclado", "25.50", 4));
    }

    @ParameterizedTest
    @ValueSource(strings = {"0", "0.00", "-1.00", "25.505", "abc", "1e3x", "10000000000.00"})
    @NullAndEmptySource
    void rejectsInvalidPrice(String price) {
        assertRejected(payload(ID, "PROD-001", "Teclado", price, 4));
    }

    @ParameterizedTest
    @ValueSource(strings = {" ", "\t"})
    @NullAndEmptySource
    void rejectsBlankSku(String sku) {
        assertRejected(payload(ID, sku, "Teclado", "25.50", 4));
    }

    @ParameterizedTest
    @ValueSource(strings = {" "})
    @NullAndEmptySource
    void rejectsBlankName(String name) {
        assertRejected(payload(ID, "PROD-001", name, "25.50", 4));
    }

    @Test
    void rejectsTextLongerThanTheColumns() {
        assertRejected(payload(ID, "S".repeat(51), "Teclado", "25.50", 4));
        assertRejected(payload(ID, "PROD-001", "N".repeat(151), "25.50", 4));
    }

    @Test
    void acceptsTextAtTheColumnLimit() {
        Product product = ProductsClient.toProduct(ID, payload(ID, "S".repeat(50), "ñ".repeat(150), "9999999999.99", 0));
        assertEquals(50, product.sku().length());
        assertEquals(150, product.name().length());
    }

    @Test
    void rejectsNegativeStock() {
        assertRejected(payload(ID, "PROD-001", "Teclado", "25.50", -1));
    }
}
