from unit_support import check_case

def test_case_0860():
    check_case('samples/python/case_0860.py', 'process_messages_860', 'lab', ['fixture-items'], [['batch', ['messages', 'fixture-items']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0860.py', 'process_messages_860', 'lab', ['xxxxxxxxxxxx'], [['batch', ['messages', 'xxxxxxxxxxxx']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0860()
