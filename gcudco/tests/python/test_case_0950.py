from unit_support import check_case

def test_case_0950():
    check_case('samples/python/case_0950.py', 'process_record_950', 'lab', ['fixture-payload'], [['write', ['record', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0950.py', 'process_record_950', 'lab', ['fixture-payload'], [['write', ['record', 'fixture-payload']]], None, None, False, 'throw')

if __name__ == "__main__":
    test_case_0950()
