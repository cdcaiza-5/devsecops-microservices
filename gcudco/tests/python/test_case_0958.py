from unit_support import check_case

def test_case_0958():
    check_case('samples/python/case_0958.py', 'process_archive_958', 'lab', ['fixture-query'], [['search', ['archive', 'fixture-query']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0958.py', 'process_archive_958', 'lab', ['fixture-query'], [['search', ['archive', 'fixture-query']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0958()
