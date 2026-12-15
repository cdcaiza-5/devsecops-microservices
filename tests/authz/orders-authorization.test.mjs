import assert from 'node:assert/strict';
import test from 'node:test';
import { api, login } from '../helpers/api-client.mjs';

test('401: pedidos protegidos rechazan solicitudes sin token', async () => {
  const response = await api('GET', '/api/v1/orders/me');
  assert.equal(response.status, 401);
});

test('403: CLIENTE no puede listar todos los pedidos', async () => {
  const customer = await login('mgomez');
  const response = await api('GET', '/api/v1/orders', { token: customer.token });
  assert.equal(response.status, 403);
});

test('404: un CLIENTE no puede consultar el pedido de otra cuenta', async () => {
  const owner = await login('mgomez');
  const other = await login('lcastro');
  const ownOrders = await api('GET', '/api/v1/orders/me?page=0&size=20', { token: owner.token });
  assert.equal(ownOrders.status, 200, ownOrders.text);
  assert.ok(ownOrders.body?.content?.length, 'el seed debe incluir pedidos para mgomez');

  const foreignOrder = await api('GET', `/api/v1/orders/${ownOrders.body.content[0].id}`, {
    token: other.token,
  });
  assert.equal(foreignOrder.status, 404);
});
