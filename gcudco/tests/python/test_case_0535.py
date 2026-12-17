from unit_support import check_case

def test_case_0535():
    check_case('samples/python/case_0535.py', 'process_service_535', 'lab', [], [['configure', ['service', 'debug', True]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0535.py', 'process_service_535', 'lab', [], [['configure', ['service', 'debug', True]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0535()
