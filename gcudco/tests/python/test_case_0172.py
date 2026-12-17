from unit_support import check_case

def test_case_0172():
    check_case('samples/python/case_0172.py', 'process_project_172', 'lab', ['fixture-tenant', 'fixture-id'], [['get', ['project', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0172.py', 'process_project_172', 'lab', ['fixture-other-tenant', 'fixture-id'], [['get', ['project', 'fixture-id']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0172()
