from unit_support import check_case

def test_case_0964():
    check_case('samples/python/case_0964.py', 'process_adapter_964', 'lab', ['https://example.invalid/fixture'], [['register', ['adapter', 'https://example.invalid/fixture']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0964.py', 'process_adapter_964', 'lab', ['https://unlisted.invalid/fixture'], [['register', ['adapter', 'https://unlisted.invalid/fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0964()
