from unit_support import check_case

def test_case_0734():
    check_case('samples/python/case_0734.py', 'process_worker_734', 'lab', [], [['configure', ['worker', 'debug', True]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0734.py', 'process_worker_734', 'lab', [], [['configure', ['worker', 'debug', True]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0734()
