from unit_support import check_case

def test_case_0258():
    check_case('samples/python/case_0258.py', 'process_request_258', 'lab', ['fixture-id'], [['complete', ['request', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0258.py', 'process_request_258', 'lab', ['fixture-id'], [['complete', ['request', 'fixture-id']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0258()
