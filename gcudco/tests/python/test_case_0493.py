from unit_support import check_case

def test_case_0493():
    check_case('samples/python/case_0493.py', 'process_invoice_493', 'lab', ['fixture-user', 'fixture-id'], [['get', ['invoice', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0493.py', 'process_invoice_493', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['get', ['invoice', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0493()
