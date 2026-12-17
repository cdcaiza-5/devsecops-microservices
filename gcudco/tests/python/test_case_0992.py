from unit_support import check_case

def test_case_0992():
    check_case('samples/python/case_0992.py', 'process_credential_992', 'lab', ['fixture-secret'], [['save', ['credential', 'fixture-secret']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0992.py', 'process_credential_992', 'lab', ['synthetic-private'], [['save', ['credential', 'synthetic-private']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0992()
