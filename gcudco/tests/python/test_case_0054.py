from unit_support import check_case

def test_case_0054():
    check_case('samples/python/case_0054.py', 'process_receipt_54', 'lab', [], [['signingKey', ['receipt', 'synthetic-key-123']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0054.py', 'process_receipt_54', 'lab', [], [['signingKey', ['receipt', 'synthetic-key-123']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0054()
