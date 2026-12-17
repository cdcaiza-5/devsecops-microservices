from unit_support import check_case

def test_case_0457():
    check_case('samples/python/case_0457.py', 'process_profile_457', 'lab', ['fixture-payload'], [['cache', ['profile', 'fixture-payload', 'public']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0457.py', 'process_profile_457', 'lab', ['fixture-payload'], [['cache', ['profile', 'fixture-payload', 'public']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0457()
