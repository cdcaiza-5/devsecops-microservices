from unit_support import check_case

def test_case_0259():
    check_case('samples/python/case_0259.py', 'process_partner_259', 'lab', ['fixture-user', 10], [['checkout', ['partner', 'fixture-user', 10]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0259.py', 'process_partner_259', 'lab', ['fixture-user', 1], [['checkout', ['partner', 'fixture-user', 1]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0259()
