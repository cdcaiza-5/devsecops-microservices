from unit_support import check_case

def test_case_0366():
    check_case('samples/python/case_0366.py', 'process_booking_366', 'lab', ['fixture-user', 10], [['checkout', ['booking', 'fixture-user', 10]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0366.py', 'process_booking_366', 'lab', ['fixture-user', 1], [['checkout', ['booking', 'fixture-user', 1]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0366()
