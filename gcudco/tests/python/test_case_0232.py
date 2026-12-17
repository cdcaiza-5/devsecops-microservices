from unit_support import check_case

def test_case_0232():
    check_case('samples/python/case_0232.py', 'process_employee_232', 'lab', ['fixture-user', 'fixture-id', 'fixture-payload'], [['update', ['employee', 'fixture-id', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0232.py', 'process_employee_232', 'lab', ['fixture-user', 'fixture-id', 'restricted-field-fixture'], [['update', ['employee', 'fixture-id', 'restricted-field-fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0232()
