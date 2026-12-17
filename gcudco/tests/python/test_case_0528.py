from unit_support import check_case

def test_case_0528():
    check_case('samples/python/case_0528.py', 'process_demo_client_528', 'lab', [], [['dependency', ['demo-client', '*']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0528.py', 'process_demo_client_528', 'lab', [], [['dependency', ['demo-client', '*']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0528()
