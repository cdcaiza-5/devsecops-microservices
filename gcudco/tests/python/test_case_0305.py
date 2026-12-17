from unit_support import check_case

def test_case_0305():
    check_case('samples/python/case_0305.py', 'process_appointment_305', 'lab', ['fixture-user', 2], [['reserve', ['appointment', 'fixture-user', 2]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0305.py', 'process_appointment_305', 'lab', ['fixture-user', 11], [['reserve', ['appointment', 'fixture-user', 11]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0305()
