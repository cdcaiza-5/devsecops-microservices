from unit_support import check_case

def test_case_0278():
    check_case('samples/python/case_0278.py', 'process_billing_278', 'lab', [], [['route', ['billing', 'v0', True]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0278.py', 'process_billing_278', 'lab', [], [['route', ['billing', 'v0', True]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0278()
