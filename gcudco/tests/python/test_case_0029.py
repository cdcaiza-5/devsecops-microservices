from unit_support import check_case

def test_case_0029():
    check_case('samples/python/case_0029.py', 'process_library_29', 'lab', ['fixture-report'], [['publish', ['library']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0029.py', 'process_library_29', 'lab', ['failed-fixture'], [['publish', ['library']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0029()
