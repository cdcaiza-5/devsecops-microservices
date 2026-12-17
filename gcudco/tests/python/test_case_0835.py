from unit_support import check_case

def test_case_0835():
    check_case('samples/python/case_0835.py', 'process_cart_835', 'lab', ['fixture-user', 10], [['checkout', ['cart', 'fixture-user', 10]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0835.py', 'process_cart_835', 'lab', ['fixture-user', 1], [['checkout', ['cart', 'fixture-user', 1]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0835()
