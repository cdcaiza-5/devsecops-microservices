from unit_support import check_case

def test_case_0556():
    check_case('samples/python/case_0556.py', 'process_workspace_556', 'lab', ['fixture-tenant', 'fixture-id'], [['get', ['workspace', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0556.py', 'process_workspace_556', 'lab', ['fixture-other-tenant', 'fixture-id'], [['get', ['workspace', 'fixture-id']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0556()
