from unit_support import check_case

def test_case_0785():
    check_case('samples/python/case_0785.py', 'process_seat_785', 'lab', ['fixture-user', 2], [['purchase', ['seat', 'fixture-user', 2]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0785.py', 'process_seat_785', 'lab', ['fixture-user', 2], [['purchase', ['seat', 'fixture-user', 2]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0785()
