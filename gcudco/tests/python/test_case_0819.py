from unit_support import check_case

def test_case_0819():
    check_case('samples/python/case_0819.py', 'process_users_819', 'lab', [], [['route', ['users', 'v0', True]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0819.py', 'process_users_819', 'lab', [], [['route', ['users', 'v0', True]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0819()
