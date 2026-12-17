from unit_support import check_case

def test_case_0288():
    check_case('samples/python/case_0288.py', 'process_coupon_288', 'lab', ['fixture-user', 'fixture-code'], [['redeem', ['coupon', 'fixture-user', 'fixture-code']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0288.py', 'process_coupon_288', 'lab', ['fixture-user', 'fixture-code'], [['redeem', ['coupon', 'fixture-user', 'fixture-code']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0288()
