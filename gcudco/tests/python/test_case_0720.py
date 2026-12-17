from unit_support import check_case

def test_case_0720():
    check_case('samples/python/case_0720.py', 'process_demo_utils_720', 'lab', [], [['registry', ['demo-utils', 'http://packages.invalid']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0720.py', 'process_demo_utils_720', 'lab', [], [['registry', ['demo-utils', 'http://packages.invalid']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0720()
