from unit_support import check_case

def test_case_0765():
    check_case('samples/python/case_0765.py', 'process_profile_765', 'lab', ['fixture-user', 'fixture-id', 'fixture-payload'], [['update', ['profile', 'fixture-id', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0765.py', 'process_profile_765', 'lab', ['fixture-unprivileged', 'fixture-other-owner', 'fixture-payload'], [['update', ['profile', 'fixture-other-owner', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0765()
