from unit_support import check_case

def test_case_0381():
    check_case('samples/python/case_0381.py', 'process_form_381', 'lab', ['fixture-payload'], [['parse', ['fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0381.py', 'process_form_381', 'lab', ['fixture-payload'], [['parse', ['fixture-payload']]], 'fixture-error', None, False, 'throw')

if __name__ == "__main__":
    test_case_0381()
