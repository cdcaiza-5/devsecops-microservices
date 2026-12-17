from unit_support import check_case

def test_case_0728():
    check_case('samples/python/case_0728.py', 'process_console_728', 'lab', ['fixture-user', 'training-pass'], [['issueSession', ['fixture-user']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0728.py', 'process_console_728', 'lab', ['fixture-user', 'incorrect-fixture'], [], None, None, False, 'normal')

if __name__ == "__main__":
    test_case_0728()
