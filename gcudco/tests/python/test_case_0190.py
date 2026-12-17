from unit_support import check_case

def test_case_0190():
    check_case('samples/python/case_0190.py', 'process_settings_190', 'lab', ['fixture-payload'], [['save', ['settings', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0190.py', 'process_settings_190', 'lab', ['fixture-payload'], [['save', ['settings', 'fixture-payload']]], True, None, False, 'throw')

if __name__ == "__main__":
    test_case_0190()
