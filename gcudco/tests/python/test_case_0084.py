from unit_support import check_case

def test_case_0084():
    check_case('samples/python/case_0084.py', 'process_records_84', 'lab', ['fixture-items'], [['batch', ['records', 'fixture-items']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0084.py', 'process_records_84', 'lab', ['xxxxxxxxxxxx'], [['batch', ['records', 'xxxxxxxxxxxx']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0084()
