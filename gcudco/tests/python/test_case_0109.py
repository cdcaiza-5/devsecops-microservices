from unit_support import check_case

def test_case_0109():
    check_case('samples/python/case_0109.py', 'process_products_109', 'db', ['fixture-value'], [['query', ["SELECT * FROM products WHERE label = 'fixture-value'"]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0109.py', 'process_products_109', 'db', ["O'Neil"], [['query', ["SELECT * FROM products WHERE label = 'O'Neil'"]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0109()
