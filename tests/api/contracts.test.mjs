import assert from 'node:assert/strict';
import test from 'node:test';
import { api, login } from '../helpers/api-client.mjs';

test('login devuelve token y perfil del usuario seed', async () => {
  const response = await api('POST', '/api/v1/auth/login', {
    body: { identifier: 'mgomez', password: process.env.SEED_PASSWORD ?? 'ClaveSegura2026!' },
  });
  assert.equal(response.status, 200, response.text);
  assert.equal(typeof response.body?.accessToken, 'string');
  assert.equal(response.body?.tokenType, 'Bearer');
  assert.equal(response.body?.user?.username, 'mgomez');
});

test('login inválido devuelve 401 con una respuesta JSON', async () => {
  const response = await api('POST', '/api/v1/auth/login', {
    body: { identifier: 'mgomez', password: 'incorrecta-para-prueba' },
  });
  assert.equal(response.status, 401);
  assert.equal(typeof response.body, 'object');
  assert.equal(response.body?.statusCode, 401);
  assert.ok(response.body?.message);
});

test('listado de productos mantiene su esquema y paginación inválida devuelve 422', async () => {
  const customer = await login('mgomez');
  const listed = await api('GET', '/api/v1/products/?page=1&limit=10', { token: customer.token });
  assert.equal(listed.status, 200);
  assert.ok(Array.isArray(listed.body));
  if (listed.body.length) {
    assert.equal(typeof listed.body[0].id, 'string');
    assert.equal(typeof listed.body[0].sku, 'string');
    assert.ok(['number', 'string'].includes(typeof listed.body[0].precio_venta));
  }

  const invalid = await api('GET', '/api/v1/products/?page=0&limit=10', { token: customer.token });
  assert.equal(invalid.status, 422);
  assert.ok(invalid.body?.detail);
});

test('pedido con cantidad inválida devuelve 400 y errores estructurados', async () => {
  const customer = await login('mgomez');
  const products = await api('GET', '/api/v1/products/?page=1&limit=10', { token: customer.token });
  const product = products.body.find(item => item.estado && !item.fecha_eliminacion);
  assert.ok(product, 'el seed debe ofrecer un producto activo');

  const invalid = await api('POST', '/api/v1/orders', {
    token: customer.token,
    body: { items: [{ productId: product.id, quantity: 0 }] },
  });
  assert.equal(invalid.status, 400);
  assert.equal(typeof invalid.body?.message, 'string');
});
