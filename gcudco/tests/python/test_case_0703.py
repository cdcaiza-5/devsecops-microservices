from unit_support import check_case

def test_case_0703():
    check_case('samples/python/case_0703.py', 'process_note_703', 'lab', ['fixture-user', 'fixture-id'], [['remove', ['note', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0703.py', 'process_note_703', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['remove', ['note', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0703()
