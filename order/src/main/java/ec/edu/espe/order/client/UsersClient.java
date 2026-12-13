package ec.edu.espe.order.client;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import ec.edu.espe.order.exception.BussinessException;
import ec.edu.espe.order.security.Actor;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpHeaders;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;
import org.springframework.web.client.RestClientException;

import java.util.List;
import java.util.Optional;
import java.util.UUID;

/** Consultas a users_db a través de su servicio propietario (ms-users-nestjs). */
@Component
public class UsersClient {

    private static final Logger log = LoggerFactory.getLogger(UsersClient.class);
    private static final String SERVICE = "usuarios";

    private final RestClient client;

    public UsersClient(
            @Value("${secureshop.users-service-url}") String baseUrl,
            MtlsHttpClientFactory clients) {
        this.client = clients.create(baseUrl);
    }

    @JsonIgnoreProperties(ignoreUnknown = true)
    record Me(UUID userId, String username, List<String> roles) {
    }

    @JsonIgnoreProperties(ignoreUnknown = true)
    public record UserSummary(UUID id, String username, String nombres, String apellidos, Boolean estado) {
        public boolean active() {
            return Boolean.TRUE.equals(estado);
        }
    }

    /** Valida el JWT y devuelve el usuario activo con sus roles vigentes. */
    public Actor authenticate(String token) {
        try {
            return client.get()
                    .uri("/api/v1/auth/me")
                    .header(HttpHeaders.AUTHORIZATION, ServiceClients.bearer(token))
                    .exchange((request, response) -> {
                        int status = response.getStatusCode().value();
                        if (status != 200) throw ServiceClients.upstream(SERVICE, status);
                        return toActor(response.bodyTo(Me.class), token);
                    });
        } catch (RestClientException exception) {
            throw ServiceClients.unavailable(SERVICE);
        }
    }

    /**
     * Busca el usuario en users_db; vacío si no existe o fue eliminado.
     * Si la respuesta no corresponde al usuario pedido, responde 503 (Zero Trust).
     */
    public Optional<UserSummary> findUser(UUID id, Actor actor) {
        try {
            return client.get()
                    .uri("/api/v1/users/{id}", id)
                    .header(HttpHeaders.AUTHORIZATION, ServiceClients.bearer(actor.accessToken()))
                    .exchange((request, response) -> {
                        int status = response.getStatusCode().value();
                        if (status == 200) return Optional.of(checkUser(id, response.bodyTo(UserSummary.class)));
                        if (status == 404 || status == 400) return Optional.<UserSummary>empty();
                        throw ServiceClients.upstream(SERVICE, status);
                    });
        } catch (RestClientException exception) {
            throw ServiceClients.unavailable(SERVICE);
        }
    }

    /** Sesión válida solo si trae id, nombre de usuario y roles sin valores nulos. */
    static Actor toActor(Me me, String token) {
        if (me == null || me.userId() == null) throw invalid("/auth/me sin id de usuario");
        if (me.username() == null || me.username().isBlank()) throw invalid("/auth/me sin nombre de usuario");
        if (me.roles() == null || me.roles().stream().anyMatch(role -> role == null || role.isBlank())) {
            throw invalid("/auth/me con roles no válidos");
        }
        return new Actor(me.userId(), me.username(), me.roles(), token);
    }

    /** El usuario devuelto debe ser el que se pidió. */
    static UserSummary checkUser(UUID requestedId, UserSummary user) {
        if (user == null) throw invalid("respuesta vacía");
        if (!requestedId.equals(user.id())) throw invalid("el id no coincide con el solicitado");
        return user;
    }

    private static BussinessException invalid(String reason) {
        log.warn("Respuesta de users-service rechazada: {}", reason);
        return ServiceClients.unavailable(SERVICE);
    }
}
