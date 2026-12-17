from unit_support import check_case

def test_case_0130():
    check_case('samples/python/case_0130.py', 'process_address_130', 'lab', ['fixture-user', 'fixture-id', 'fixture-payload'], [['update', ['address', 'fixture-id', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0130.py', 'process_address_130', 'lab', ['fixture-unprivileged', 'fixture-other-owner', 'fixture-payload'], [['update', ['address', 'fixture-other-owner', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0130()
