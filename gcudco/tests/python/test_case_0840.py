from unit_support import check_case

def test_case_0840():
    check_case('samples/python/case_0840.py', 'process_logs_840', 'lab', ['fixture-user'], [['exportAll', ['logs']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0840.py', 'process_logs_840', 'lab', ['fixture-user'], [['exportAll', ['logs']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0840()
