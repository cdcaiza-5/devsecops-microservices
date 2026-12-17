from unit_support import check_case

def test_case_0286():
    check_case('samples/python/case_0286.py', 'process_api_key_286', 'lab', ['fixture-secret'], [['save', ['api-key', 'fixture-secret']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0286.py', 'process_api_key_286', 'lab', ['synthetic-private'], [['save', ['api-key', 'synthetic-private']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0286()
