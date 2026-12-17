from unit_support import check_case

def test_case_0525():
    check_case('samples/python/case_0525.py', 'process_recovery_525', 'lab', ['fixture-user', 'fixture-token', 'fixture-new'], [['changePassword', ['fixture-user', 'fixture-new']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0525.py', 'process_recovery_525', 'lab', ['fixture-user', 'invalid-fixture', 'fixture-new'], [['changePassword', ['fixture-user', 'fixture-new']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0525()
