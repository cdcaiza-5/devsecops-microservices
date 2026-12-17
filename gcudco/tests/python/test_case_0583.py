from unit_support import check_case

def test_case_0583():
    check_case('samples/python/case_0583.py', 'process_orders_583', 'db', ['fixture-value'], [['query', ['SELECT * FROM orders ORDER BY fixture-value']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0583.py', 'process_orders_583', 'db', ['fixture_unknown'], [['query', ['SELECT * FROM orders ORDER BY fixture_unknown']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0583()
