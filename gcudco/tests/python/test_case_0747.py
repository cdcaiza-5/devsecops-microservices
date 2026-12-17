from unit_support import check_case

def test_case_0747():
    check_case('samples/python/case_0747.py', 'process_signout_747', 'lab', ['fixture-session'], [['redirect', ['signout']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0747.py', 'process_signout_747', 'lab', ['fixture-session'], [['redirect', ['signout']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0747()
