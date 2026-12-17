from unit_support import check_case

def test_case_0987():
    check_case('samples/python/case_0987.py', 'process_order_987', 'lab', ['fixture-tenant'], [['all', ['order']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0987.py', 'process_order_987', 'lab', ['fixture-other-tenant'], [['all', ['order']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0987()
