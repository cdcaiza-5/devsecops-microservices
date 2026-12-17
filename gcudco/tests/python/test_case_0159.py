from unit_support import check_case

def test_case_0159():
    check_case('samples/python/case_0159.py', 'process_login_159', 'lab', ['fixture-user', 'fixture-password'], [['issueSession', ['fixture-user']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0159.py', 'process_login_159', 'lab', ['fixture-user', 'incorrect-fixture'], [['issueSession', ['fixture-user']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0159()
