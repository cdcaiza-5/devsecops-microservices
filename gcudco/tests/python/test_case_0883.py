from unit_support import check_case

def test_case_0883():
    check_case('samples/python/case_0883.py', 'process_review_883', 'lab', ['fixture-user', 'fixture-payload'], [['submit', ['review', 'fixture-user', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0883.py', 'process_review_883', 'lab', ['fixture-user', 'fixture-payload'], [['submit', ['review', 'fixture-user', 'fixture-payload']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0883()
