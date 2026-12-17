from unit_support import check_case

def test_case_0240():
    check_case('samples/python/case_0240.py', 'process_expense_240', 'lab', ['fixture-user', 'fixture-id', True], [['setField', ['expense', 'fixture-id', 'approved', True]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0240.py', 'process_expense_240', 'lab', ['fixture-user', 'fixture-id', True], [['setField', ['expense', 'fixture-id', 'approved', True]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0240()
