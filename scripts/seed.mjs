#!/usr/bin/env node
// Carga los datos de demostración en un entorno levantado con Docker Compose.
//
//   docker compose --env-file .env up --build --detach --wait
//   node scripts/seed.mjs
//
// 1. Rol de registro, usuarios, roles y menús (users-service).
// 2. Categorías y productos (seed de product-service, con sello de integridad).
// 3. Pedidos coherentes creados por la API de orders-service. order_db rechaza
//    los INSERT directos, así que no hay otra forma válida de sembrarlos.
//
// Se puede ejecutar varias veces: si los clientes ya tienen pedidos, el paso 3
// no crea más. Al final comprueba con /api/v1/orders/integrity que ningún
// pedido tenga hallazgos. Variables opcionales: GATEWAY_URL, SEED_PASSWORD,
// DEMO_ACCESS_CODE (si EMAIL_MFA_ENABLED=true) y COMPOSE_ENV_FILE.

import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { request } from 'node:https';
import { resolve } from 'node:path';

const root = resolve(import.meta.dirname, '..');
const gateway = new URL(process.env.GATEWAY_URL ?? 'https://localhost:8443');
const ca = readFileSync(resolve(root, 'credentials/public/ca.crt'));
const password = process.env.SEED_PASSWORD ?? 'ClaveSegura2026!'; // gitleaks:allow (clave pública del seed de demostración)
const envFile = process.env.COMPOSE_ENV_FILE ?? '.env';

function compose(...args) {
  execFileSync('docker', ['compose', '--env-file', envFile, ...args], { cwd: root, stdio: 'inherit' });
}

function api(method, path, { token, body } = {}) {
  const payload = body === undefined ? undefined : JSON.stringify(body);
  const headers = { Accept: 'application/json' };
  if (payload) Object.assign(headers, { 'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(payload) });
  if (token) headers.Authorization = `Bearer ${token}`;
  return new Promise((done, fail) => {
    const req = request(new URL(path, gateway), { method, headers, ca }, res => {
      let text = '';
      res.setEncoding('utf8');
      res.on('data', chunk => { text += chunk; });
      res.on('end', () => {
        let json = null;
        try { json = text ? JSON.parse(text) : null; } catch { /* respuesta no JSON */ }
        done({ status: res.statusCode, body: json, text });
      });
    });
    req.on('error', fail);
    req.end(payload);
  });
}

const sleep = ms => new Promise(r => setTimeout(r, ms));

// El gateway limita la creación de pedidos; ante 429 se espera y se reintenta.
async function call(method, path, options, expected) {
  for (let attempt = 1; ; attempt++) {
    const res = await api(method, path, options);
    if (res.status === 429 && attempt < 6) { await sleep(15000); continue; }
    if (res.status !== expected) {
      throw new Error(`${method} ${path} respondió ${res.status}: ${res.text.slice(0, 300)}`);
    }
    return res.body;
  }
}

async function login(identifier) {
  let session = await call('POST', '/api/v1/auth/login', { body: { identifier, password } }, 200);
  if (session?.requiresEmailCode) {
    const code = process.env.DEMO_ACCESS_CODE;
    if (!code) throw new Error('EMAIL_MFA_ENABLED=true: defina DEMO_ACCESS_CODE para usar las cuentas del seed');
    session = await call('POST', '/api/v1/auth/email-code/verify',
      { body: { challengeId: session.challengeId, code } }, 200);
  }
  if (!session?.accessToken) throw new Error(`No se obtuvo sesión para ${identifier}`);
  const me = await call('GET', '/api/v1/auth/me', { token: session.accessToken }, 200);
  return { token: session.accessToken, userId: me.userId, username: identifier };
}

const createOrder = (actor, items, extra = {}) =>
  call('POST', '/api/v1/orders', { token: actor.token, body: { items, ...extra } }, 201);

const setStatus = (actor, order, status) =>
  call('PATCH', `/api/v1/orders/${order.id}/status`, { token: actor.token, body: { status } }, 200);

// La verificación multibase (orders ↔ users ↔ products) no debe encontrar
// pedidos con sello roto, usuarios o productos inexistentes.
async function verifyIntegrity(admin) {
  const report = await call('GET', '/api/v1/orders/integrity', { token: admin.token }, 200);
  if (report.ordersWithProblems !== 0) {
    throw new Error(`La verificación de integridad encontró ${report.ordersWithProblems} pedido(s) con problemas`);
  }
  console.log(`Integridad confirmada: ${report.ordersChecked} pedido(s) revisados sin hallazgos.`);
}

async function seedOrders() {
  const admin = await login('jperez');      // ADMIN
  const operator = await login('amendoza'); // OPERADOR
  const ana = await login('mgomez');        // CLIENTE
  const luis = await login('lcastro');      // CLIENTE

  const mine = await call('GET', '/api/v1/orders/me?size=1', { token: ana.token }, 200);
  const existing = mine?.page?.totalElements ?? mine?.totalElements ?? mine?.content?.length ?? 0;
  if (existing > 0) {
    console.log('Los clientes del seed ya tienen pedidos; no se crean más.');
    await verifyIntegrity(admin);
    return;
  }

  const products = (await call('GET', '/api/v1/products/?page=1&limit=50', { token: admin.token }, 200))
    .filter(p => p.estado && !p.fecha_eliminacion && p.stock >= 3);
  if (products.length < 3) throw new Error('Se necesitan al menos 3 productos activos con stock; ejecute primero el seed de productos');
  const [p1, p2, p3] = products;
  const line = (product, quantity) => ({ productId: product.id, quantity });

  // mgomez: un pedido pendiente y otro confirmado y completado por el operador.
  await createOrder(ana, [line(p1, 1), line(p2, 2)], { observations: 'Entrega en horario de oficina' });
  const done = await createOrder(ana, [line(p3, 1)]);
  await setStatus(operator, done, 'CONFIRMED');
  await setStatus(operator, done, 'COMPLETED');

  // lcastro: uno pendiente, uno que él mismo cancela y uno que el administrador
  // crea a su nombre y confirma.
  await createOrder(luis, [line(p2, 1)]);
  const cancelled = await createOrder(luis, [line(p1, 1)]);
  await setStatus(luis, cancelled, 'CANCELLED');
  const forLuis = await createOrder(admin, [line(p3, 2)], { userId: luis.userId, observations: 'Pedido registrado por ventas' });
  await setStatus(admin, forLuis, 'CONFIRMED');

  console.log('Pedidos creados: 5 (2 PENDING, 1 CONFIRMED, 1 COMPLETED, 1 CANCELLED).');
  await verifyIntegrity(admin);
}

console.log('1/3 Usuarios, roles y menús');
compose('exec', '-T', 'users', 'node', 'dist/database/bootstrap-client-role.js');
compose('exec', '-T', 'users', 'node', 'dist/database/seed.js');
console.log('2/3 Categorías y productos');
compose('exec', '-T', 'products', 'python', '-m', 'app.db.seed');
console.log('3/3 Pedidos');
await seedOrders();
console.log('Seed completo.');
