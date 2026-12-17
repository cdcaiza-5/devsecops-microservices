from unit_support import check_case

def test_case_0207():
    check_case('samples/python/case_0207.py', 'process_member_207', 'lab', ['fixture-user', 'fixture-id'], [['getFull', ['member', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0207.py', 'process_member_207', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['getFull', ['member', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0207()
