from unit_support import check_case

def test_case_0777():
    check_case('samples/python/case_0777.py', 'process_release_777', 'lab', ['fixture-package'], [['approveDependency', ['fixture-package']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0777.py', 'process_release_777', 'lab', ['fixture-package'], [['approveDependency', ['fixture-package']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0777()
