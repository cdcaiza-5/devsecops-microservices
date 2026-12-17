from unit_support import check_case

def test_case_0103():
    check_case('samples/python/case_0103.py', 'process_profiles_103', 'lab', [], [['route', ['profiles', 'retired', True]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0103.py', 'process_profiles_103', 'lab', [], [['route', ['profiles', 'retired', True]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0103()
