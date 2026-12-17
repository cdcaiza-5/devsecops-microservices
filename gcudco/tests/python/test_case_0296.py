from unit_support import check_case

def test_case_0296():
    check_case('samples/python/case_0296.py', 'process_theme_296', 'lab', ['fixture-payload'], [['setConfig', ['theme', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0296.py', 'process_theme_296', 'lab', ['untrusted-fixture'], [['setConfig', ['theme', 'untrusted-fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0296()
