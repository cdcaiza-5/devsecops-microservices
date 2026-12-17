from unit_support import check_case

def test_case_0108():
    check_case('samples/python/case_0108.py', 'process_stock_108', 'lab', ['fixture-user', 2], [['reserve', ['stock', 'fixture-user', 2]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0108.py', 'process_stock_108', 'lab', ['fixture-user', 11], [['reserve', ['stock', 'fixture-user', 11]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0108()
