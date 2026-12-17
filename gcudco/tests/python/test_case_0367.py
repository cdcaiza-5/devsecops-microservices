from unit_support import check_case

def test_case_0367():
    check_case('samples/python/case_0367.py', 'process_feedback_367', 'lab', ['fixture-user', 'fixture-payload'], [['submit', ['feedback', 'fixture-user', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0367.py', 'process_feedback_367', 'lab', ['fixture-user', 'fixture-payload'], [['submit', ['feedback', 'fixture-user', 'fixture-payload']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0367()
