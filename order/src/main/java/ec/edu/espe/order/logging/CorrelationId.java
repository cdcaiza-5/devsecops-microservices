package ec.edu.espe.order.logging;

import org.slf4j.MDC;
import org.springframework.http.client.ClientHttpRequestInterceptor;

import java.util.UUID;
import java.util.regex.Pattern;

/**
 * Identificador de correlación (X-Request-Id) de la petición en curso.
 * Viaja en el MDC (logs), en las llamadas a otros servicios y en order_audit.
 */
public final class CorrelationId {

    public static final String HEADER = "X-Request-Id";
    public static final String MDC_KEY = "requestId";

    // Solo caracteres seguros: evita inyección en logs y cabe en order_audit.request_id.
    private static final Pattern VALID = Pattern.compile("[A-Za-z0-9._-]{1,64}");

    private CorrelationId() {
    }

    /** El id recibido si es válido; si no, uno nuevo. */
    public static String resolve(String received) {
        return received != null && VALID.matcher(received).matches() ? received : UUID.randomUUID().toString();
    }

    /** Id de la petición en curso, o cadena vacía fuera de una petición HTTP. */
    public static String current() {
        String id = MDC.get(MDC_KEY);
        return id == null ? "" : id;
    }

    /** Añade el id en curso a las llamadas salientes. */
    public static ClientHttpRequestInterceptor propagate() {
        return (request, body, execution) -> {
            String id = current();
            if (!id.isEmpty()) request.getHeaders().set(HEADER, id);
            return execution.execute(request, body);
        };
    }
}
