from unit_support import check_case

def test_case_0967():
    check_case('samples/python/case_0967.py', 'process_receipt_967', 'lab', ['fixture-payload'], [['write', ['receipt', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0967.py', 'process_receipt_967', 'lab', ['fixture-payload'], [['write', ['receipt', 'fixture-payload']]], None, None, False, 'throw')

if __name__ == "__main__":
    test_case_0967()
