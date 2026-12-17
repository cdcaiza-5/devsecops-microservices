from unit_support import check_case

def test_case_0440():
    check_case('samples/python/case_0440.py', 'process_preview_440', 'lab', ['https://example.invalid/fixture'], [['mockFetch', ['https://example.invalid/fixture']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0440.py', 'process_preview_440', 'lab', ['https://unlisted.invalid/fixture'], [['mockFetch', ['https://unlisted.invalid/fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0440()
