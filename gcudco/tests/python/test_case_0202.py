from unit_support import check_case

def test_case_0202():
    check_case('samples/python/case_0202.py', 'process_products_202', 'lab', [3], [['page', ['products', 3]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0202.py', 'process_products_202', 'lab', [11], [['page', ['products', 11]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0202()
