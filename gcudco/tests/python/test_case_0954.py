from unit_support import check_case

def test_case_0954():
    check_case('samples/python/case_0954.py', 'process_member_954', 'lab', ['fixture-user', 'fixture-code', 'fixture-new'], [['changePassword', ['fixture-user', 'fixture-new']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0954.py', 'process_member_954', 'lab', ['fixture-user', 'invalid-fixture', 'fixture-new'], [['changePassword', ['fixture-user', 'fixture-new']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0954()
