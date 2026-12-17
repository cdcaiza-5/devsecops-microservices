from unit_support import check_case

def test_case_0908():
    check_case('samples/python/case_0908.py', 'process_message_908', 'lab', ['fixture-id'], [['get', ['message', 'fixture-id']]], 10, None, False, 'normal')
    check_case('samples/python/case_0908.py', 'process_message_908', 'lab', ['fixture-id'], [['get', ['message', 'fixture-id']]], None, None, True, 'null')

if __name__ == "__main__":
    test_case_0908()
