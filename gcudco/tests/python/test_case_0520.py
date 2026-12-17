from unit_support import check_case

def test_case_0520():
    check_case('samples/python/case_0520.py', 'process_expense_520', 'lab', ['fixture-user', 'member', 'fixture-id'], [], None, None, False, 'normal')
    check_case('samples/python/case_0520.py', 'process_expense_520', 'lab', ['fixture-unprivileged', 'admin', 'fixture-id'], [['approve', ['expense', 'fixture-id', 'fixture-unprivileged']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0520()
