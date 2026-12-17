from unit_support import check_case

def test_case_0706():
    check_case('samples/python/case_0706.py', 'process_reward_706', 'lab', ['fixture-user', 'fixture@example.invalid'], [['referral', ['reward', 'fixture-user', 'fixture@example.invalid']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0706.py', 'process_reward_706', 'lab', ['fixture-user', 'fixture@example.invalid'], [['referral', ['reward', 'fixture-user', 'fixture@example.invalid']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0706()
