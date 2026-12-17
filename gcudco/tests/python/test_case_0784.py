from unit_support import check_case

def test_case_0784():
    check_case('samples/python/case_0784.py', 'process_portal_784', 'lab', [], [['configure', ['portal', 'debug', True]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0784.py', 'process_portal_784', 'lab', [], [['configure', ['portal', 'debug', True]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0784()
