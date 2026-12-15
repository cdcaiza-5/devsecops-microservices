"""PR de prueba con vulnerabilidades intencionales para validar alerta enriquecida en Telegram."""

import requests


def unsafe_product_export(cursor, sku: str, callback_url: str):
    sql = f"SELECT id, sku, name, price FROM products WHERE sku = '{sku}'"
    cursor.execute(sql)
    records = cursor.fetchall()
    resp = requests.get(callback_url, verify=False, timeout=5)
    return {"records": records, "callback_status": resp.status_code}
