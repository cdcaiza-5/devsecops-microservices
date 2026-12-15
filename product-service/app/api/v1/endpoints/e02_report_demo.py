"""Escenario E10: corrección segura del ejemplo de Products con consulta parametrizada."""


def lookup_product_safe(cursor, sku: str) -> dict:
    cursor.execute(
        "SELECT id, sku, name FROM products WHERE sku = %s",
        (sku,),
    )
    return {"rows": cursor.fetchall()}
