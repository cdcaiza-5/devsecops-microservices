package ec.edu.espe.order.client;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonProperty;
import ec.edu.espe.order.exception.BussinessException;
import ec.edu.espe.order.security.Actor;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpHeaders;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;
import org.springframework.web.client.RestClientException;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.Optional;
import java.util.UUID;

/** Consultas a product_db a través de su servicio propietario (product-service). */
@Component
public class ProductsClient {

    private static final Logger log = LoggerFactory.getLogger(ProductsClient.class);
    private static final String SERVICE = "productos";
    // Límites de order_items (db/init/01-schema.sql).
    private static final int SKU_MAX = 50;
    private static final int NAME_MAX = 150;
    private static final BigDecimal PRICE_MAX = new BigDecimal("9999999999.99");

    private final RestClient client;

    public ProductsClient(
            @Value("${secureshop.products-service-url}") String baseUrl,
            MtlsHttpClientFactory clients) {
        this.client = clients.create(baseUrl);
    }

    @JsonIgnoreProperties(ignoreUnknown = true)
    record ProductPayload(
            UUID id,
            String sku,
            String nombre,
            @JsonProperty("precio_venta") String precioVenta,
            Integer stock,
            Boolean estado,
            @JsonProperty("fecha_eliminacion") String fechaEliminacion) {
    }

    /** Datos del catálogo que se copian al detalle del pedido. */
    public record Product(UUID id, String sku, String name, BigDecimal price, int stock, boolean active) {
    }

    /**
     * Busca el producto en product_db; vacío si no existe o fue eliminado.
     * La respuesta se valida antes de usarla (Zero Trust): si no es coherente,
     * responde 503 y el pedido no se guarda.
     */
    public Optional<Product> findProduct(UUID id, Actor actor) {
        try {
            return client.get()
                    .uri("/api/v1/products/{id}", id)
                    .header(HttpHeaders.AUTHORIZATION, ServiceClients.bearer(actor.accessToken()))
                    .exchange((request, response) -> {
                        int status = response.getStatusCode().value();
                        if (status == 404 || status == 422) return Optional.<Product>empty();
                        if (status != 200) throw ServiceClients.upstream(SERVICE, status);
                        return Optional.of(toProduct(id, response.bodyTo(ProductPayload.class)));
                    });
        } catch (RestClientException exception) {
            throw ServiceClients.unavailable(SERVICE);
        }
    }

    /** Convierte la respuesta en {@link Product} solo si cumple las reglas de order_items. */
    static Product toProduct(UUID requestedId, ProductPayload payload) {
        if (payload == null) throw invalid("respuesta vacía");
        if (!requestedId.equals(payload.id())) throw invalid("el id no coincide con el solicitado");
        String sku = ServiceClients.requireText(payload.sku(), SKU_MAX);
        if (sku == null) throw invalid("SKU vacío o de más de " + SKU_MAX + " caracteres");
        String name = ServiceClients.requireText(payload.nombre(), NAME_MAX);
        if (name == null) throw invalid("nombre vacío o de más de " + NAME_MAX + " caracteres");
        BigDecimal price = parsePrice(payload.precioVenta());
        if (price == null) throw invalid("precio no válido");
        int stock = payload.stock() == null ? 0 : payload.stock();
        if (stock < 0) throw invalid("stock negativo");
        boolean active = Boolean.TRUE.equals(payload.estado()) && payload.fechaEliminacion() == null;
        return new Product(payload.id(), sku, name, price, stock, active);
    }

    /** Precio mayor que cero, con 2 decimales como máximo y que quepa en DECIMAL(12,2). */
    private static BigDecimal parsePrice(String raw) {
        if (raw == null) return null;
        try {
            BigDecimal price = new BigDecimal(raw.trim()).setScale(2, RoundingMode.UNNECESSARY);
            return price.signum() > 0 && price.compareTo(PRICE_MAX) <= 0 ? price : null;
        } catch (NumberFormatException | ArithmeticException exception) {
            return null;
        }
    }

    private static BussinessException invalid(String reason) {
        log.warn("Respuesta de product-service rechazada: {}", reason);
        return ServiceClients.unavailable(SERVICE);
    }
}
