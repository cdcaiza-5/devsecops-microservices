from unit_support import check_case

def test_case_0597():
    check_case('samples/python/case_0597.py', 'process_account_597', 'lab', ['fixture-id'], [['internalRecord', ['account', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0597.py', 'process_account_597', 'lab', ['fixture-id'], [['internalRecord', ['account', 'fixture-id']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0597()
