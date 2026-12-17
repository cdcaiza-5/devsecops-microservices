from unit_support import check_case

def test_case_0456():
    check_case('samples/python/case_0456.py', 'process_catalog_456', 'lab', ['fixture-query'], [['search', ['catalog', 'fixture-query']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0456.py', 'process_catalog_456', 'lab', ['fixture-query'], [['search', ['catalog', 'fixture-query']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0456()
