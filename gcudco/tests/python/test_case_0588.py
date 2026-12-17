from unit_support import check_case

def test_case_0588():
    check_case('samples/python/case_0588.py', 'process_document_588', 'lab', ['fixture-user', 'fixture-id'], [['get', ['document', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0588.py', 'process_document_588', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['get', ['document', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0588()
