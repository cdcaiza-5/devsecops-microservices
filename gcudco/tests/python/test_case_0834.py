from unit_support import check_case

def test_case_0834():
    check_case('samples/python/case_0834.py', 'process_api_834', 'lab', [], [['header', ['Access-Control-Allow-Origin', '*']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0834.py', 'process_api_834', 'lab', [], [['header', ['Access-Control-Allow-Origin', '*']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0834()
