from unit_support import check_case

def test_case_0659():
    check_case('samples/python/case_0659.py', 'process_attachment_659', 'lab', ['fixture-user', 'fixture-id'], [['remove', ['attachment', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0659.py', 'process_attachment_659', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['remove', ['attachment', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0659()
