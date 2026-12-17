from unit_support import check_case

def test_case_0307():
    check_case('samples/python/case_0307.py', 'process_update_307', 'lab', ['fixture-payload', 'fixture-signature'], [['apply', ['update', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0307.py', 'process_update_307', 'lab', ['fixture-payload', 'invalid-fixture'], [['apply', ['update', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0307()
