from unit_support import check_case

def test_case_0968():
    check_case('samples/python/case_0968.py', 'process_portal_968', 'lab', ['fixture-user', 'fixture-password'], [['verifyPassword', ['fixture-user', 'fixture-password']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0968.py', 'process_portal_968', 'lab', ['fixture-user', 'fixture-password'], [['verifyPassword', ['fixture-user', 'fixture-password']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0968()
