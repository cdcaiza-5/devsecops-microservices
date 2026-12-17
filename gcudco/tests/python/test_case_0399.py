from unit_support import check_case

def test_case_0399():
    check_case('samples/python/case_0399.py', 'process_import_399', 'lab', ['fixture-payload'], [['parse', ['fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0399.py', 'process_import_399', 'lab', ['xxxxxxxxxxxx'], [['parse', ['xxxxxxxxxxxx']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0399()
