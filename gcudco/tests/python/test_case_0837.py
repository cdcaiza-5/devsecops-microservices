from unit_support import check_case

def test_case_0837():
    check_case('samples/python/case_0837.py', 'process_partner_837', 'lab', ['fixture-user', 'fixture-payload'], [['issueSession', ['fixture-user']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0837.py', 'process_partner_837', 'lab', ['fixture-user', 'unverified-fixture'], [['issueSession', ['fixture-user']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0837()
