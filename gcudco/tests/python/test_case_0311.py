from unit_support import check_case

def test_case_0311():
    check_case('samples/python/case_0311.py', 'process_account_311', 'lab', ['fixture-user', 'fixture-id'], [['remove', ['account', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0311.py', 'process_account_311', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['remove', ['account', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0311()
