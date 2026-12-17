from unit_support import check_case

def test_case_0779():
    check_case('samples/python/case_0779.py', 'process_audit_779', None, ['fixture-message'], [], None, 'event: fixture-message', False, 'normal')
    check_case('samples/python/case_0779.py', 'process_audit_779', None, ['first\nsecond'], [], None, 'event: first\nsecond', False, 'normal')

if __name__ == "__main__":
    test_case_0779()
