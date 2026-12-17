from unit_support import check_case

def test_case_0265():
    check_case('samples/python/case_0265.py', 'process_transactions_265', 'lab', ['fixture-user'], [['exportAll', ['transactions']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0265.py', 'process_transactions_265', 'lab', ['fixture-user'], [['exportAll', ['transactions']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0265()
