from unit_support import check_case

def test_case_0821():
    check_case('samples/python/case_0821.py', 'process_console_821', 'lab', [], [['configure', ['console', 'password', 'training-default']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0821.py', 'process_console_821', 'lab', [], [['configure', ['console', 'password', 'training-default']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0821()
