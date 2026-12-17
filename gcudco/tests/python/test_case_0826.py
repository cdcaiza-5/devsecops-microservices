from unit_support import check_case

def test_case_0826():
    check_case('samples/python/case_0826.py', 'process_events_826', 'lab', [3], [['page', ['events', 3]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0826.py', 'process_events_826', 'lab', [11], [['page', ['events', 11]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0826()
