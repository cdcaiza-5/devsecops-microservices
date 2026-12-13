#!/bin/sh
# Comprobaciones de humo sobre el stack levantado con `make up`.
# Son las del job "Build and smoke test" de la CI original de SecureShop:
# redirección HTTP, endpoints HTTPS, 401 sin token, mTLS entre servicios y
# rechazo de pedidos insertados por SQL directo.
set -eu

COMPOSE=${COMPOSE:-"docker compose --env-file .env.example"}
CA=credentials/public/ca.crt
GATEWAY=https://localhost:8443

echo "== Redirección HTTP a HTTPS"
location=$(curl --silent --output /dev/null --write-out '%{redirect_url}' --max-time 15 http://localhost:8088/ping)
case "$location" in
  https://localhost:8443/*) ;;
  *) echo "Redirección HTTP inesperada: $location"; exit 1 ;;
esac

echo "== Endpoints HTTPS a través del gateway"
for path in /ping /auth/login /api/v1/health /api/v1/health/products /api/v1/health/orders; do
  curl --fail --silent --show-error --max-time 15 --cacert "$CA" --output /dev/null "$GATEWAY$path"
done

echo "== Pedidos sin token responden 401"
status=$(curl --silent --output /dev/null --write-out '%{http_code}' --max-time 15 --cacert "$CA" "$GATEWAY/api/v1/orders?size=1")
if [ "$status" != 401 ]; then
  echo "GET /api/v1/orders sin token devolvió $status (se esperaba 401)"
  exit 1
fi

echo "== mTLS entre servicios"
if $COMPOSE exec -T orders sh -c 'curl --silent --max-time 5 --cacert "$TLS_CA_FILE" https://users:3001/api/v1/health' >/dev/null 2>&1; then
  echo "users-service aceptó una conexión sin certificado de cliente"
  exit 1
fi
$COMPOSE exec -T orders sh -c 'curl --fail --silent --max-time 5 --cacert "$TLS_CA_FILE" --cert "$TLS_CERT_FILE" --key "$TLS_KEY_FILE" https://users:3001/api/v1/health' >/dev/null
$COMPOSE exec -T orders sh -c 'curl --fail --silent --max-time 5 --cacert "$TLS_CA_FILE" --cert "$TLS_CERT_FILE" --key "$TLS_KEY_FILE" https://products:8000/health' >/dev/null

echo "== order_db rechaza pedidos insertados por SQL directo"
set +e
output=$($COMPOSE exec -T order-db sh -c \
  'MYSQL_PWD="$MYSQL_PASSWORD" mysql -u"$MYSQL_USER" "$MYSQL_DATABASE" -e "INSERT INTO orders (id, user_id, created_at, updated_at) VALUES (UUID_TO_BIN(UUID()), UUID_TO_BIN(UUID()), NOW(), NOW())"' 2>&1)
status=$?
set -e
echo "$output"
if [ "$status" -eq 0 ] || ! echo "$output" | grep -q 'sello de integridad'; then
  echo "order_db aceptó un pedido sin sello de integridad"
  exit 1
fi

echo "Comprobaciones de humo superadas."
