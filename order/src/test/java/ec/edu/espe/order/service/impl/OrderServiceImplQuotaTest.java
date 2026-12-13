package ec.edu.espe.order.service.impl;

import ec.edu.espe.order.client.ProductsClient;
import ec.edu.espe.order.client.UsersClient;
import ec.edu.espe.order.dto.CreateOrderItemRequest;
import ec.edu.espe.order.dto.CreateOrderRequest;
import ec.edu.espe.order.entity.Order;
import ec.edu.espe.order.entity.OrderStatus;
import ec.edu.espe.order.exception.BussinessException;
import ec.edu.espe.order.integrity.OrderIntegrity;
import ec.edu.espe.order.repository.OrderRepository;
import ec.edu.espe.order.security.Actor;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.http.HttpStatus;
import org.springframework.transaction.PlatformTransactionManager;
import org.springframework.transaction.TransactionDefinition;
import org.springframework.transaction.TransactionStatus;

import java.math.BigDecimal;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

class OrderServiceImplQuotaTest {

    private final OrderRepository repository = mock(OrderRepository.class);
    private final ProductsClient products = mock(ProductsClient.class);
    private final PlatformTransactionManager transactions = mock(PlatformTransactionManager.class);
    private final OrderIntegrity integrity = mock(OrderIntegrity.class);
    private final OrderServiceImpl service = new OrderServiceImpl(repository, mock(UsersClient.class), products,
            integrity, transactions);

    @BeforeEach
    void configureTransactionAndSeals() {
        when(transactions.getTransaction(any(TransactionDefinition.class))).thenReturn(mock(TransactionStatus.class));
        when(integrity.sealItem(any())).thenReturn("item-seal");
        when(integrity.sealOrder(any(Order.class), anyInt())).thenReturn("order-seal");
        when(integrity.isIntact(any(Order.class))).thenReturn(true);
        when(repository.saveAndFlush(any(Order.class))).thenAnswer(call -> call.getArgument(0));
    }

    @Test
    void permitsFifthPendingOrderForUser() {
        UUID userId = UUID.randomUUID();
        UUID productId = UUID.randomUUID();
        Actor actor = new Actor(userId, "customer", List.of(Actor.CLIENTE), "token");
        when(repository.countByUserIdAndStatusAndDeletedAtIsNull(userId, OrderStatus.PENDING)).thenReturn(4L);
        when(products.findProduct(productId, actor)).thenReturn(Optional.of(
                new ProductsClient.Product(productId, "SKU-1", "Product", new BigDecimal("9.99"), 5, true)));

        service.create(actor, request(userId, productId));

        verify(repository).saveAndFlush(any(Order.class));
    }

    @Test
    void rejectsSixthPendingOrderWithoutPersisting() {
        UUID userId = UUID.randomUUID();
        UUID productId = UUID.randomUUID();
        Actor actor = new Actor(userId, "customer", List.of(Actor.CLIENTE), "token");
        when(repository.countByUserIdAndStatusAndDeletedAtIsNull(userId, OrderStatus.PENDING)).thenReturn(5L);
        when(products.findProduct(productId, actor)).thenReturn(Optional.of(
                new ProductsClient.Product(productId, "SKU-1", "Product", new BigDecimal("9.99"), 5, true)));

        BussinessException error = assertThrows(BussinessException.class, () -> service.create(actor, request(userId, productId)));

        assertEquals(HttpStatus.TOO_MANY_REQUESTS, error.getStatus());
        assertEquals("Demasiados pedidos pendientes", error.getMessage());
        verify(repository, never()).saveAndFlush(any(Order.class));
    }

    @Test
    void countsQuotaIndependentlyForEachUser() {
        UUID firstUser = UUID.randomUUID();
        UUID secondUser = UUID.randomUUID();
        UUID productId = UUID.randomUUID();
        Actor firstActor = new Actor(firstUser, "customer-1", List.of(Actor.CLIENTE), "token-1");
        Actor secondActor = new Actor(secondUser, "customer-2", List.of(Actor.CLIENTE), "token-2");
        when(repository.countByUserIdAndStatusAndDeletedAtIsNull(firstUser, OrderStatus.PENDING)).thenReturn(5L);
        when(repository.countByUserIdAndStatusAndDeletedAtIsNull(secondUser, OrderStatus.PENDING)).thenReturn(0L);
        when(products.findProduct(productId, firstActor)).thenReturn(Optional.of(
                new ProductsClient.Product(productId, "SKU-1", "Product", new BigDecimal("9.99"), 5, true)));
        when(products.findProduct(productId, secondActor)).thenReturn(Optional.of(
                new ProductsClient.Product(productId, "SKU-1", "Product", new BigDecimal("9.99"), 5, true)));

        assertThrows(BussinessException.class, () -> service.create(firstActor, request(firstUser, productId)));
        service.create(secondActor, request(secondUser, productId));

        verify(repository).countByUserIdAndStatusAndDeletedAtIsNull(firstUser, OrderStatus.PENDING);
        verify(repository).countByUserIdAndStatusAndDeletedAtIsNull(secondUser, OrderStatus.PENDING);
        verify(repository, times(1)).saveAndFlush(any(Order.class));
    }

    private CreateOrderRequest request(UUID userId, UUID productId) {
        CreateOrderItemRequest item = new CreateOrderItemRequest();
        item.setProductId(productId);
        item.setQuantity(1);
        CreateOrderRequest request = new CreateOrderRequest();
        request.setUserId(userId);
        request.setItems(List.of(item));
        return request;
    }
}
