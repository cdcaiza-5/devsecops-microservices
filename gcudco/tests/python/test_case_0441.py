from unit_support import check_case

def test_case_0441():
    check_case('samples/python/case_0441.py', 'process_credential_441', None, ['fixture-secret'], [], None, 'fixture-secret', False, 'normal')
    check_case('samples/python/case_0441.py', 'process_credential_441', None, ['synthetic-private'], [], None, 'synthetic-private', False, 'normal')

if __name__ == "__main__":
    test_case_0441()
