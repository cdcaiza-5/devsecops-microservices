from unit_support import check_case

def test_case_0246():
    check_case('samples/python/case_0246.py', 'process_token_246', 'lab', [], [['signingKey', ['token', 'synthetic-key-123']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0246.py', 'process_token_246', 'lab', [], [['signingKey', ['token', 'synthetic-key-123']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0246()
