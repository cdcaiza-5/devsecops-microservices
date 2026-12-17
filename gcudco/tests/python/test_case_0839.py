from unit_support import check_case

def test_case_0839():
    check_case('samples/python/case_0839.py', 'process_marketplace_839', 'lab', ['fixture-user', 10], [['checkout', ['marketplace', 'fixture-user', 10]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0839.py', 'process_marketplace_839', 'lab', ['fixture-user', 1], [['checkout', ['marketplace', 'fixture-user', 1]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0839()
