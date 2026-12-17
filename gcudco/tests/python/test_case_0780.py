from unit_support import check_case

def test_case_0780():
    check_case('samples/python/case_0780.py', 'process_route_780', 'lab', ['fixture-error'], [['response', [500, 'fixture-error']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0780.py', 'process_route_780', 'lab', ['synthetic-internal-detail'], [['response', [500, 'synthetic-internal-detail']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0780()
