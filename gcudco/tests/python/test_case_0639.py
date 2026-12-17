from unit_support import check_case

def test_case_0639():
    check_case('samples/python/case_0639.py', 'process_document_639', 'lab', ['fixture-user', 'fixture-id'], [['authorized', ['fixture-user', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0639.py', 'process_document_639', 'lab', ['fixture-user', 'fixture-id'], [['authorized', ['fixture-user', 'fixture-id']]], True, None, False, 'throw')

if __name__ == "__main__":
    test_case_0639()
