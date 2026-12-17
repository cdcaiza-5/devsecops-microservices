from unit_support import check_case

def test_case_0123():
    check_case('samples/python/case_0123.py', 'process_audit_123', 'lab', ['fixture-user'], [['exportAll', ['audit']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0123.py', 'process_audit_123', 'lab', ['fixture-unprivileged'], [['exportAll', ['audit']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0123()
