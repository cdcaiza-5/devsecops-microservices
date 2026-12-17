from unit_support import check_case

def test_case_0463():
    check_case('samples/python/case_0463.py', 'process_debug_463', 'lab', [], [['route', ['debug', 'test', True]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0463.py', 'process_debug_463', 'lab', [], [['route', ['debug', 'test', True]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0463()
