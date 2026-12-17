from unit_support import check_case

def test_case_0740():
    check_case('samples/python/case_0740.py', 'process_leave_740', 'lab', ['fixture-user', 'fixture-id'], [['approve', ['leave', 'fixture-id', 'fixture-user']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0740.py', 'process_leave_740', 'lab', ['fixture-user', 'fixture-id'], [['approve', ['leave', 'fixture-id', 'fixture-user']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0740()
