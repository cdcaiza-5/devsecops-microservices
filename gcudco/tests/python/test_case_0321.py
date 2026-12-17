from unit_support import check_case

def test_case_0321():
    check_case('samples/python/case_0321.py', 'process_wallet_321', 'lab', ['fixture-user', 5], [['credit', ['wallet', 'fixture-user', 5]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0321.py', 'process_wallet_321', 'lab', ['fixture-user', -1], [['credit', ['wallet', 'fixture-user', -1]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0321()
