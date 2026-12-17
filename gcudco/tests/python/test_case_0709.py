from unit_support import check_case

def test_case_0709():
    check_case('samples/python/case_0709.py', 'process_profile_709', 'lab', ['fixture-tenant'], [['all', ['profile']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0709.py', 'process_profile_709', 'lab', ['fixture-other-tenant'], [['all', ['profile']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0709()
