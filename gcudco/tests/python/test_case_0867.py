from unit_support import check_case

def test_case_0867():
    check_case('samples/python/case_0867.py', 'process_application_867', 'lab', ['fixture-user', 'fixture-id', True], [['setField', ['application', 'fixture-id', 'approved', True]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0867.py', 'process_application_867', 'lab', ['fixture-user', 'fixture-id', True], [['setField', ['application', 'fixture-id', 'approved', True]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0867()
