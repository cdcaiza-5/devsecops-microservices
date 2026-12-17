from unit_support import check_case

def test_case_0596():
    check_case('samples/python/case_0596.py', 'process_record_596', 'lab', ['fixture-user', 'fixture-id'], [['remove', ['record', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0596.py', 'process_record_596', 'lab', ['fixture-user', 'fixture-id'], [['remove', ['record', 'fixture-id']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0596()
