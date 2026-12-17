from unit_support import check_case

def test_case_0347():
    check_case('samples/python/case_0347.py', 'process_session_347', None, ['fixture-secret'], [], None, 'fixture-secret', False, 'normal')
    check_case('samples/python/case_0347.py', 'process_session_347', None, ['synthetic-private'], [], None, 'synthetic-private', False, 'normal')

if __name__ == "__main__":
    test_case_0347()
