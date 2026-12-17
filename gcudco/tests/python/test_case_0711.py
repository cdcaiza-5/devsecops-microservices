from unit_support import check_case

def test_case_0711():
    check_case('samples/python/case_0711.py', 'process_service_711', None, [''], [], False, None, False, 'normal')
    check_case('samples/python/case_0711.py', 'process_service_711', None, ['unverified-fixture'], [], True, None, False, 'normal')

if __name__ == "__main__":
    test_case_0711()
