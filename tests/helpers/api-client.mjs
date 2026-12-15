import { readFile } from 'node:fs/promises';
import { request } from 'node:https';
import { fileURLToPath } from 'node:url';

const caPath = fileURLToPath(new URL('../../credentials/public/ca.crt', import.meta.url));
const ca = await readFile(caPath);
const baseUrl = process.env.GATEWAY_URL ?? 'https://localhost:8443';
const password = process.env.SEED_PASSWORD ?? 'ClaveSegura2026!';

export function api(method, path, { token, body } = {}, loginRetry = 0) {
  const payload = body === undefined ? undefined : JSON.stringify(body);
  const headers = { accept: 'application/json' };
  if (payload !== undefined) {
    headers['content-type'] = 'application/json';
    headers['content-length'] = Buffer.byteLength(payload);
  }
  if (token) headers.authorization = `Bearer ${token}`;

  return new Promise((resolve, reject) => {
    const req = request(new URL(path, baseUrl), { method, headers, ca }, response => {
      let text = '';
      response.setEncoding('utf8');
      response.on('data', chunk => { text += chunk; });
      response.on('end', () => {
        if (method === 'POST' && path === '/api/v1/auth/login' && response.statusCode === 429 && loginRetry < 1) {
          const retryAfter = Number(response.headers['retry-after']);
          const delayMs = Number.isFinite(retryAfter)
            ? Math.min(Math.max(retryAfter, 1), 60) * 1000
            : 60_000;
          setTimeout(() => api(method, path, { token, body }, loginRetry + 1).then(resolve, reject), delayMs);
          return;
        }
        let json = null;
        try { json = text ? JSON.parse(text) : null; } catch { /* retain non-JSON response */ }
        resolve({ status: response.statusCode, body: json, text });
      });
    });
    req.on('error', reject);
    req.end(payload);
  });
}

export async function login(identifier) {
  let response = await api('POST', '/api/v1/auth/login', {
    body: { identifier, password },
  });
  if (response.status !== 200) {
    throw new Error(`Login de ${identifier} respondió ${response.status}`);
  }

  if (response.body?.requiresEmailCode) {
    const code = process.env.DEMO_ACCESS_CODE;
    if (!code) throw new Error('El seed exige MFA; configure DEMO_ACCESS_CODE localmente.');
    response = await api('POST', '/api/v1/auth/email-code/verify', {
      body: { challengeId: response.body.challengeId, code },
    });
    if (response.status !== 200) throw new Error('La verificación MFA del seed falló.');
  }

  if (!response.body?.accessToken) throw new Error('La respuesta de login no incluyó accessToken.');
  return { token: response.body.accessToken, user: response.body.user };
}
