from unit_support import check_case

def test_case_0194():
    check_case('samples/python/case_0194.py', 'process_gateway_194', 'lab', [], [['deploy', ['gateway', 'unknown']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0194.py', 'process_gateway_194', 'lab', [], [['deploy', ['gateway', 'unknown']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0194()
