from unit_support import check_case

def test_case_0436():
    check_case('samples/python/case_0436.py', 'process_comment_436', None, ['fixture-value'], [], '<p>fixture-value</p>', None, False, 'normal')
    check_case('samples/python/case_0436.py', 'process_comment_436', None, ['<fixture>'], [], '<p><fixture></p>', None, False, 'normal')

if __name__ == "__main__":
    test_case_0436()
