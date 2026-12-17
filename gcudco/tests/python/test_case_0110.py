from unit_support import check_case

def test_case_0110():
    check_case('samples/python/case_0110.py', 'process_customer_110', 'lab', ['fixture-user', 'fixture-id'], [['getFull', ['customer', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0110.py', 'process_customer_110', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['getFull', ['customer', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0110()
