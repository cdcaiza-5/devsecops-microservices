from unit_support import check_case

def test_case_0363():
    check_case('samples/python/case_0363.py', 'process_preview_363', 'lab', ['fixture-token'], [['cookie', ['preview', 'fixture-token', False]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0363.py', 'process_preview_363', 'lab', ['fixture-token'], [['cookie', ['preview', 'fixture-token', False]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0363()
