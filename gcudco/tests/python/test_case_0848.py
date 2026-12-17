from unit_support import check_case

def test_case_0848():
    check_case('samples/python/case_0848.py', 'process_access_848', None, ['fixture-message'], [], None, 'event: fixture-message', False, 'normal')
    check_case('samples/python/case_0848.py', 'process_access_848', None, ['first\nsecond'], [], None, 'event: first\nsecond', False, 'normal')

if __name__ == "__main__":
    test_case_0848()
