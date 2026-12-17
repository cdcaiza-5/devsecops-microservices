from unit_support import check_case

def test_case_0593():
    check_case('samples/python/case_0593.py', 'process_gateway_593', None, [''], [], False, None, False, 'normal')
    check_case('samples/python/case_0593.py', 'process_gateway_593', None, ['unverified-fixture'], [], True, None, False, 'normal')

if __name__ == "__main__":
    test_case_0593()
