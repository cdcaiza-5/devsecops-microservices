from unit_support import check_case

def test_case_0091():
    check_case('samples/python/case_0091.py', 'process_member_91', 'lab', ['fixture-user', 'fixture-password'], [['issueSession', ['fixture-user']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0091.py', 'process_member_91', 'lab', ['fixture-user', 'incorrect-fixture'], [['issueSession', ['fixture-user']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0091()
