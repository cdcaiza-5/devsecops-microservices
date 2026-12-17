from unit_support import check_case

def test_case_0458():
    check_case('samples/python/case_0458.py', 'process_operator_458', 'lab', ['fixture-user', 'fixture-id', 'admin'], [['setField', ['operator', 'fixture-id', 'role', 'admin']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0458.py', 'process_operator_458', 'lab', ['fixture-user', 'fixture-id', 'admin'], [['setField', ['operator', 'fixture-id', 'role', 'admin']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0458()
