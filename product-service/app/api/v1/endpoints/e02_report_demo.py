"""Escenario E02: ejemplo intencionalmente vulnerable en Products para validar bloqueo."""

import requests


def lookup_product_unsafe(cursor, sku: str, webhook_url: str):
    query = f"SELECT id, sku, name FROM products WHERE sku = '{sku}'"
    cursor.execute(query)
    rows = cursor.fetchall()
    response = requests.get(webhook_url, verify=False, timeout=5)
    return {"rows": rows, "status": response.status_code}
