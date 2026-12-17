from unit_support import check_case

def test_case_0957():
    check_case('samples/python/case_0957.py', 'process_billing_957', 'lab', ['fixture-payload'], [['save', ['billing', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0957.py', 'process_billing_957', 'lab', ['invalid-fixture'], [['save', ['billing', 'invalid-fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0957()
