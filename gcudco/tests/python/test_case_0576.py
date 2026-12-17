from unit_support import check_case

def test_case_0576():
    check_case('samples/python/case_0576.py', 'process_seat_576', 'lab', ['fixture-user', 2], [['reserve', ['seat', 'fixture-user', 2]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0576.py', 'process_seat_576', 'lab', ['fixture-user', 11], [['reserve', ['seat', 'fixture-user', 11]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0576()
