from unit_support import check_case

def test_case_0488():
    check_case('samples/python/case_0488.py', 'process_catalog_488', 'lab', ['https://example.invalid/fixture'], [['mockImport', ['https://example.invalid/fixture']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0488.py', 'process_catalog_488', 'lab', ['https://unlisted.invalid/fixture'], [['mockImport', ['https://unlisted.invalid/fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0488()
