from unit_support import check_case

def test_case_0230():
    check_case('samples/python/case_0230.py', 'process_payment_230', 'lab', ['fixture-event', 'fixture-signature'], [['process', ['payment', 'fixture-event']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0230.py', 'process_payment_230', 'lab', ['fixture-event', 'invalid-fixture'], [['process', ['payment', 'fixture-event']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0230()
