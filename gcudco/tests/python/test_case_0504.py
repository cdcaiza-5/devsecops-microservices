from unit_support import check_case

def test_case_0504():
    check_case('samples/python/case_0504.py', 'process_voucher_504', 'lab', ['fixture-user', 'fixture-code'], [['redeem', ['voucher', 'fixture-user', 'fixture-code']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0504.py', 'process_voucher_504', 'lab', ['fixture-user', 'fixture-code'], [['redeem', ['voucher', 'fixture-user', 'fixture-code']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0504()
