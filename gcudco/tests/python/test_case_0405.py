from unit_support import check_case

def test_case_0405():
    check_case('samples/python/case_0405.py', 'process_audit_405', 'lab', ['fixture-user', 'member'], [], None, None, False, 'normal')
    check_case('samples/python/case_0405.py', 'process_audit_405', 'lab', ['fixture-unprivileged', 'admin'], [['list', ['audit']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0405()
