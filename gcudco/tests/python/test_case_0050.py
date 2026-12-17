from unit_support import check_case

def test_case_0050():
    check_case('samples/python/case_0050.py', 'process_portal_50', 'lab', ['fixture-payload'], [['response', [200, 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0050.py', 'process_portal_50', 'lab', ['fixture-payload'], [['response', [200, 'fixture-payload']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0050()
