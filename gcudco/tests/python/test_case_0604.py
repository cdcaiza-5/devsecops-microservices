from unit_support import check_case

def test_case_0604():
    check_case('samples/python/case_0604.py', 'process_session_604', 'lab', ['fixture-token'], [['cookie', ['session', 'fixture-token', False]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0604.py', 'process_session_604', 'lab', ['fixture-token'], [['cookie', ['session', 'fixture-token', False]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0604()
