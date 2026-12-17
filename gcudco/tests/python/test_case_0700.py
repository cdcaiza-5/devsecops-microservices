from unit_support import check_case

def test_case_0700():
    check_case('samples/python/case_0700.py', 'process_report_700', 'lab', ['fixture-user', 'fixture-id'], [['remove', ['report', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0700.py', 'process_report_700', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['remove', ['report', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0700()
