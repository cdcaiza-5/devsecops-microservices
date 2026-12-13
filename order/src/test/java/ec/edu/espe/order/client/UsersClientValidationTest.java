package ec.edu.espe.order.client;

import ec.edu.espe.order.client.UsersClient.Me;
import ec.edu.espe.order.client.UsersClient.UserSummary;
import ec.edu.espe.order.exception.BussinessException;
import ec.edu.espe.order.security.Actor;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.function.Executable;
import org.springframework.http.HttpStatus;

import java.util.Arrays;
import java.util.List;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

/** TAM-05: las respuestas de users-service se validan antes de confiar en ellas. */
class UsersClientValidationTest {

    private static final UUID ID = UUID.fromString("22222222-2222-2222-2222-222222222222");

    private static void assertRejected(Executable call) {
        BussinessException error = assertThrows(BussinessException.class, call);
        assertEquals(HttpStatus.SERVICE_UNAVAILABLE, error.getStatus());
    }

    @Test
    void acceptsCoherentSession() {
        Actor actor = UsersClient.toActor(new Me(ID, "cliente1", List.of("cliente")), "token");
        assertEquals(ID, actor.userId());
        assertTrue(actor.hasRole(Actor.CLIENTE));
    }

    @Test
    void rejectsIncompleteSession() {
        assertRejected(() -> UsersClient.toActor(null, "token"));
        assertRejected(() -> UsersClient.toActor(new Me(null, "cliente1", List.of("CLIENTE")), "token"));
        assertRejected(() -> UsersClient.toActor(new Me(ID, " ", List.of("CLIENTE")), "token"));
        assertRejected(() -> UsersClient.toActor(new Me(ID, "cliente1", null), "token"));
        assertRejected(() -> UsersClient.toActor(new Me(ID, "cliente1", Arrays.asList("CLIENTE", null)), "token"));
    }

    @Test
    void acceptsRequestedUser() {
        UserSummary user = new UserSummary(ID, "cliente1", "Ana", "Pérez", true);
        assertSame(user, UsersClient.checkUser(ID, user));
    }

    @Test
    void rejectsAnotherOrMissingUser() {
        assertRejected(() -> UsersClient.checkUser(ID, null));
        assertRejected(() -> UsersClient.checkUser(ID, new UserSummary(UUID.randomUUID(), "otro", "B", "C", true)));
        assertRejected(() -> UsersClient.checkUser(ID, new UserSummary(null, "cliente1", "Ana", "Pérez", true)));
    }
}
