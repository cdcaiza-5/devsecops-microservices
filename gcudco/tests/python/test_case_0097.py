from unit_support import check_case

def test_case_0097():
    check_case('samples/python/case_0097.py', 'process_staff_97', 'lab', ['fixture-user', 'fixture-password'], [['issueSession', ['fixture-user']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0097.py', 'process_staff_97', 'lab', ['fixture-user', 'incorrect-fixture'], [['issueSession', ['fixture-user']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0097()
