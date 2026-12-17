from unit_support import check_case

def test_case_0629():
    check_case('samples/python/case_0629.py', 'process_staff_629', 'lab', ['fixture-user', 'member'], [], None, None, False, 'normal')
    check_case('samples/python/case_0629.py', 'process_staff_629', 'lab', ['fixture-unprivileged', 'admin'], [['list', ['staff']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0629()
