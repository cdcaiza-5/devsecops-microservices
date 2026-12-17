from unit_support import check_case

def test_case_0359():
    check_case('samples/python/case_0359.py', 'process_orders_359', 'lab', [], [['route', ['orders', 'retired', True]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0359.py', 'process_orders_359', 'lab', [], [['route', ['orders', 'retired', True]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0359()
