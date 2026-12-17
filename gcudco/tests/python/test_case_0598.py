from unit_support import check_case

def test_case_0598():
    check_case('samples/python/case_0598.py', 'process_expense_598', 'lab', ['fixture-user', 'fixture-id'], [['approve', ['expense', 'fixture-id', 'fixture-user']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0598.py', 'process_expense_598', 'lab', ['fixture-user', 'fixture-id'], [['approve', ['expense', 'fixture-id', 'fixture-user']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0598()
