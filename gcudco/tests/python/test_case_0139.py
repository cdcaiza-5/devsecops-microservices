from unit_support import check_case

def test_case_0139():
    check_case('samples/python/case_0139.py', 'process_build_139', 'lab', ['fixture-package'], [['approveDependency', ['fixture-package']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0139.py', 'process_build_139', 'lab', ['fixture-package'], [['approveDependency', ['fixture-package']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0139()
