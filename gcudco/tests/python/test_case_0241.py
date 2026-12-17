from unit_support import check_case

def test_case_0241():
    check_case('samples/python/case_0241.py', 'process_archive_241', 'lab', ['fixture-artifact', 'fixture-digest'], [['stage', ['archive', 'fixture-artifact']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0241.py', 'process_archive_241', 'lab', ['fixture-artifact', 'invalid-fixture'], [['stage', ['archive', 'fixture-artifact']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0241()
