from unit_support import check_case

def test_case_0056():
    check_case('samples/python/case_0056.py', 'process_resource_56', 'lab', ['https://example.invalid/fixture'], [['mockFollow', ['https://example.invalid/fixture']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0056.py', 'process_resource_56', 'lab', ['https://unlisted.invalid/fixture'], [['mockFollow', ['https://unlisted.invalid/fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0056()
