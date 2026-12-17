from unit_support import check_case

def test_case_0215():
    check_case('samples/python/case_0215.py', 'process_points_215', 'lab', ['fixture-user', 5], [['credit', ['points', 'fixture-user', 5]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0215.py', 'process_points_215', 'lab', ['fixture-user', -1], [['credit', ['points', 'fixture-user', -1]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0215()
