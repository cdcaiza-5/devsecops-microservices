from unit_support import check_case

def test_case_0390():
    check_case('samples/python/case_0390.py', 'process_comment_390', 'lab', ['fixture-id'], [['get', ['comment', 'fixture-id']]], 10, None, False, 'normal')
    check_case('samples/python/case_0390.py', 'process_comment_390', 'lab', ['fixture-id'], [['get', ['comment', 'fixture-id']]], None, None, True, 'null')

if __name__ == "__main__":
    test_case_0390()
