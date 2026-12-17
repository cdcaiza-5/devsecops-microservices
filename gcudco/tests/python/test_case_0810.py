from unit_support import check_case

def test_case_0810():
    check_case('samples/python/case_0810.py', 'process_policy_810', 'lab', ['fixture-user', 'fixture-id'], [['remove', ['policy', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0810.py', 'process_policy_810', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['remove', ['policy', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0810()
