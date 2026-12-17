from unit_support import check_case

def test_case_0981():
    check_case('samples/python/case_0981.py', 'process_diagnostics_981', 'lab', [], [['route', ['diagnostics', 'test', True]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0981.py', 'process_diagnostics_981', 'lab', [], [['route', ['diagnostics', 'test', True]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0981()
