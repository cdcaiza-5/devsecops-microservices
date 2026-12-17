from unit_support import check_case

def test_case_0662():
    check_case('samples/python/case_0662.py', 'process_reset_662', None, [], [], '@range', None, False, 'normal')
    check_case('samples/python/case_0662.py', 'process_reset_662', None, [], [], '@range', None, False, 'normal')

if __name__ == "__main__":
    test_case_0662()
