from unit_support import check_case

def test_case_0649():
    check_case('samples/python/case_0649.py', 'process_signin_649', 'lab', ['fixture-user', 'fixture-password'], [['verifyPassword', ['fixture-user', 'fixture-password']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0649.py', 'process_signin_649', 'lab', ['fixture-user', 'fixture-password'], [['verifyPassword', ['fixture-user', 'fixture-password']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0649()
