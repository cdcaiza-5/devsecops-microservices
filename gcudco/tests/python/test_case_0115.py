from unit_support import check_case

def test_case_0115():
    check_case('samples/python/case_0115.py', 'process_logout_115', 'lab', ['fixture-session'], [['redirect', ['logout']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0115.py', 'process_logout_115', 'lab', ['fixture-session'], [['redirect', ['logout']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0115()
