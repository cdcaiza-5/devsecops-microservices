from unit_support import check_case

def test_case_0862():
    check_case('samples/python/case_0862.py', 'process_extension_862', 'lab', ['fixture-artifact'], [['importData', ['extension', 'fixture-artifact']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0862.py', 'process_extension_862', 'lab', ['unsigned-fixture'], [['importData', ['extension', 'unsigned-fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0862()
