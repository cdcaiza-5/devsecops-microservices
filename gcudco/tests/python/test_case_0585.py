from unit_support import check_case

def test_case_0585():
    check_case('samples/python/case_0585.py', 'process_settings_585', 'lab', ['fixture-payload', 'fixture-signature'], [['apply', ['settings', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0585.py', 'process_settings_585', 'lab', ['fixture-payload', 'invalid-fixture'], [['apply', ['settings', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0585()
