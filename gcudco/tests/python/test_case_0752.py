from unit_support import check_case

def test_case_0752():
    check_case('samples/python/case_0752.py', 'process_invite_752', 'lab', ['fixture-user', 'fixture@example.invalid'], [['referral', ['invite', 'fixture-user', 'fixture@example.invalid']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0752.py', 'process_invite_752', 'lab', ['fixture-user', 'fixture@example.invalid'], [['referral', ['invite', 'fixture-user', 'fixture@example.invalid']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0752()
