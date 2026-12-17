from unit_support import check_case

def test_case_0543():
    check_case('samples/python/case_0543.py', 'process_worker_543', 'lab', ['https://example.invalid/fixture'], [['register', ['worker', 'https://example.invalid/fixture']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0543.py', 'process_worker_543', 'lab', ['https://unlisted.invalid/fixture'], [['register', ['worker', 'https://unlisted.invalid/fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0543()
