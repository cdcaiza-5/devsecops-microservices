from unit_support import check_case

def test_case_0727():
    check_case('samples/python/case_0727.py', 'process_demo_ui_727', 'lab', [], [['registry', ['demo-ui', 'http://packages.invalid']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0727.py', 'process_demo_ui_727', 'lab', [], [['registry', ['demo-ui', 'http://packages.invalid']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0727()
