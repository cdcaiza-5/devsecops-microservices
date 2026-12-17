from unit_support import check_case

def test_case_0376():
    check_case('samples/python/case_0376.py', 'process_federation_376', 'lab', ['fixture-user', 'fixture-payload'], [['issueSession', ['fixture-user']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0376.py', 'process_federation_376', 'lab', ['fixture-user', 'unverified-fixture'], [['issueSession', ['fixture-user']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0376()
