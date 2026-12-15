import assert from 'node:assert/strict';
import test from 'node:test';
import { api, login } from '../helpers/api-client.mjs';

test('cliente inicia sesión, consulta productos, crea un pedido y lo consulta', async t => {
  const customer = await login('mgomez');
  let createdOrder;
  t.after(async () => {
    if (createdOrder?.status === 'PENDING') {
      await api('PATCH', `/api/v1/orders/${createdOrder.id}/status`, {
        token: customer.token,
        body: { status: 'CANCELLED' },
      });
    }
  });
  assert.equal(customer.user?.username, 'mgomez');

  const productsResponse = await api('GET', '/api/v1/products/?page=1&limit=50', {
    token: customer.token,
  });
  assert.equal(productsResponse.status, 200);
  assert.ok(Array.isArray(productsResponse.body));
  const product = productsResponse.body.find(item => item.estado && !item.fecha_eliminacion && item.stock > 0);
  assert.ok(product, 'el seed debe ofrecer un producto activo con stock');

  const created = await api('POST', '/api/v1/orders', {
    token: customer.token,
    body: { items: [{ productId: product.id, quantity: 1 }] },
  });
  assert.equal(created.status, 201, created.text);
  createdOrder = created.body;
  assert.ok(created.body?.id);
  assert.equal(created.body.status, 'PENDING');
  assert.equal(created.body.items?.[0]?.productId, product.id);

  const retrieved = await api('GET', `/api/v1/orders/${created.body.id}`, {
    token: customer.token,
  });
  assert.equal(retrieved.status, 200);
  assert.equal(retrieved.body.id, created.body.id);
  assert.equal(retrieved.body.integrityValid, true);
});
