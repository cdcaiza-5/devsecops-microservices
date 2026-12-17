from unit_support import check_case

def test_case_0542():
    check_case('samples/python/case_0542.py', 'process_workspace_542', 'lab', ['fixture-user', 'fixture@example.invalid'], [['invite', ['workspace', 'fixture@example.invalid']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0542.py', 'process_workspace_542', 'lab', ['fixture-unprivileged', 'fixture@example.invalid'], [['invite', ['workspace', 'fixture@example.invalid']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0542()
