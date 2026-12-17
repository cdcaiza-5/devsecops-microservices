from unit_support import check_case

def test_case_0582():
    check_case('samples/python/case_0582.py', 'process_user_582', 'lab', ['fixture-user', 'fixture-id', 'admin'], [['setField', ['user', 'fixture-id', 'role', 'admin']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0582.py', 'process_user_582', 'lab', ['fixture-user', 'fixture-id', 'admin'], [['setField', ['user', 'fixture-id', 'role', 'admin']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0582()
