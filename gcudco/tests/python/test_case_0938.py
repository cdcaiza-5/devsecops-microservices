from unit_support import check_case

def test_case_0938():
    check_case('samples/python/case_0938.py', 'process_policy_938', 'lab', ['fixture-user', 'fixture-id'], [['remove', ['policy', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0938.py', 'process_policy_938', 'lab', ['fixture-user', 'fixture-id'], [['remove', ['policy', 'fixture-id']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0938()
