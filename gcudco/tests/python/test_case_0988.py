from unit_support import check_case

def test_case_0988():
    check_case('samples/python/case_0988.py', 'process_reset_988', 'lab', ['fixture-user', 'fixture-token', 'fixture-new'], [['changePassword', ['fixture-user', 'fixture-new']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0988.py', 'process_reset_988', 'lab', ['fixture-user', 'invalid-fixture', 'fixture-new'], [['changePassword', ['fixture-user', 'fixture-new']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0988()
