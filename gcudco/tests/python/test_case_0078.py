from unit_support import check_case

def test_case_0078():
    check_case('samples/python/case_0078.py', 'process_mobile_78', 'lab', ['fixture-token'], [['lookupSession', ['fixture-token']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0078.py', 'process_mobile_78', 'lab', ['expired-fixture'], [['lookupSession', ['expired-fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0078()
