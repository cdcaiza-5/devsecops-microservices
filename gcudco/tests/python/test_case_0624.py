from unit_support import check_case

def test_case_0624():
    check_case('samples/python/case_0624.py', 'process_import_624', 'lab', ['fixture-payload'], [['parse', ['fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0624.py', 'process_import_624', 'lab', ['fixture-payload'], [['parse', ['fixture-payload']]], 'fixture-error', None, False, 'throw')

if __name__ == "__main__":
    test_case_0624()
