from unit_support import check_case

def test_case_0836():
    check_case('samples/python/case_0836.py', 'process_profile_836', 'lab', ['fixture-payload'], [['save', ['profile', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0836.py', 'process_profile_836', 'lab', ['fixture-payload'], [['save', ['profile', 'fixture-payload']]], True, None, False, 'throw')

if __name__ == "__main__":
    test_case_0836()
