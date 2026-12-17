from unit_support import check_case

def test_case_0459():
    check_case('samples/python/case_0459.py', 'process_api_459', 'lab', ['fixture-payload'], [['response', [200, 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0459.py', 'process_api_459', 'lab', ['fixture-payload'], [['response', [200, 'fixture-payload']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0459()
