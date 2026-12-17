from unit_support import check_case

def test_case_0251():
    check_case('samples/python/case_0251.py', 'process_backend_251', 'lab', [], [['deploy', ['backend', 'unknown']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0251.py', 'process_backend_251', 'lab', [], [['deploy', ['backend', 'unknown']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0251()
