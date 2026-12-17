from unit_support import check_case

def test_case_0426():
    check_case('samples/python/case_0426.py', 'process_receipt_426', 'lab', ['fixture-user', 'fixture-id'], [['download', ['receipt', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0426.py', 'process_receipt_426', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['download', ['receipt', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0426()
