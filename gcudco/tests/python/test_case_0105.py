from unit_support import check_case

def test_case_0105():
    check_case('samples/python/case_0105.py', 'process_refund_105', 'lab', ['fixture-id'], [['complete', ['refund', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0105.py', 'process_refund_105', 'lab', ['fixture-id'], [['complete', ['refund', 'fixture-id']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0105()
