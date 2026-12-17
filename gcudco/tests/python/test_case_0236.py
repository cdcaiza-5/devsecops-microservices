from unit_support import check_case

def test_case_0236():
    check_case('samples/python/case_0236.py', 'process_document_236', 'lab', ['https://example.invalid/fixture'], [['mockProxy', ['https://example.invalid/fixture']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0236.py', 'process_document_236', 'lab', ['https://unlisted.invalid/fixture'], [['mockProxy', ['https://unlisted.invalid/fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0236()
