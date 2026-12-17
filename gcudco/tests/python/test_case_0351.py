from unit_support import check_case

def test_case_0351():
    check_case('samples/python/case_0351.py', 'process_invite_351', None, [], [], '@range', None, False, 'normal')
    check_case('samples/python/case_0351.py', 'process_invite_351', None, [], [], '@range', None, False, 'normal')

if __name__ == "__main__":
    test_case_0351()
