from unit_support import check_case

def test_case_0371():
    check_case('samples/python/case_0371.py', 'process_bundle_371', 'lab', ['fixture-artifact', 'fixture-digest'], [['stage', ['bundle', 'fixture-artifact']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0371.py', 'process_bundle_371', 'lab', ['fixture-artifact', 'invalid-fixture'], [['stage', ['bundle', 'fixture-artifact']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0371()
