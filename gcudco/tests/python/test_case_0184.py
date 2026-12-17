from unit_support import check_case

def test_case_0184():
    check_case('samples/python/case_0184.py', 'process_announcement_184', 'lab', ['fixture-user', 'fixture-id'], [['remove', ['announcement', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0184.py', 'process_announcement_184', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['remove', ['announcement', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0184()
