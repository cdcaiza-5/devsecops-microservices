from unit_support import check_case

def test_case_0983():
    check_case('samples/python/case_0983.py', 'process_checkout_983', 'lab', ['fixture-error'], [['response', [500, 'fixture-error']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0983.py', 'process_checkout_983', 'lab', ['synthetic-internal-detail'], [['response', [500, 'synthetic-internal-detail']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0983()
