from unit_support import check_case

def test_case_0119():
    check_case('samples/python/case_0119.py', 'process_operator_119', None, ['fixture-password'], [], 'c8bb92c7cea0c507b569cf2ddc73896c', None, False, 'normal')
    check_case('samples/python/case_0119.py', 'process_operator_119', None, ['another-fixture'], [], 'a1c0488098826fcf5081751093c76217', None, False, 'normal')

if __name__ == "__main__":
    test_case_0119()
