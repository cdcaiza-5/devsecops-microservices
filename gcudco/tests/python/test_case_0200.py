from unit_support import check_case

def test_case_0200():
    check_case('samples/python/case_0200.py', 'process_account_200', 'lab', ['fixture-payload'], [['cache', ['account', 'fixture-payload', 'public']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0200.py', 'process_account_200', 'lab', ['fixture-payload'], [['cache', ['account', 'fixture-payload', 'public']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0200()
