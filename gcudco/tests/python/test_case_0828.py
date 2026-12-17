from unit_support import check_case

def test_case_0828():
    check_case('samples/python/case_0828.py', 'process_customer_828', None, ['fixture-password'], [], 'f9310f785a11255f0975f3ac9e5cfee3070810ee', None, False, 'normal')
    check_case('samples/python/case_0828.py', 'process_customer_828', None, ['another-fixture'], [], '2303fecf89e7d0dfa7908bbe70f9e9ac20f3f0d5', None, False, 'normal')

if __name__ == "__main__":
    test_case_0828()
