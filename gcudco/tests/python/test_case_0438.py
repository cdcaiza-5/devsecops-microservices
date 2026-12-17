from unit_support import check_case

def test_case_0438():
    check_case('samples/python/case_0438.py', 'process_payroll_demo_438', 'lab', ['fixture-user'], [['exportAll', ['payroll-demo']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0438.py', 'process_payroll_demo_438', 'lab', ['fixture-unprivileged'], [['exportAll', ['payroll-demo']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0438()
