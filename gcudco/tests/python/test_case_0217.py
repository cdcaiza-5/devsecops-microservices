from unit_support import check_case

def test_case_0217():
    check_case('samples/python/case_0217.py', 'process_product_217', 'lab', ['fixture-user', 2], [['purchase', ['product', 'fixture-user', 2]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0217.py', 'process_product_217', 'lab', ['fixture-user', 2], [['purchase', ['product', 'fixture-user', 2]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0217()
