from unit_support import check_case

def test_case_0140():
    check_case('samples/python/case_0140.py', 'process_worker_140', 'lab', [], [['configure', ['worker', 'password', 'training-default']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0140.py', 'process_worker_140', 'lab', [], [['configure', ['worker', 'password', 'training-default']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0140()
