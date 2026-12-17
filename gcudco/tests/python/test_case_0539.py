from unit_support import check_case

def test_case_0539():
    check_case('samples/python/case_0539.py', 'process_member_539', None, ['fixture-password'], [], 'c8bb92c7cea0c507b569cf2ddc73896c', None, False, 'normal')
    check_case('samples/python/case_0539.py', 'process_member_539', None, ['another-fixture'], [], 'a1c0488098826fcf5081751093c76217', None, False, 'normal')

if __name__ == "__main__":
    test_case_0539()
