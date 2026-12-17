from unit_support import check_case

def test_case_0719():
    check_case('samples/python/case_0719.py', 'process_gateway_719', 'lab', ['fixture-user', 'fixture-payload'], [['setConfig', ['gateway', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0719.py', 'process_gateway_719', 'lab', ['fixture-unprivileged', 'fixture-payload'], [['setConfig', ['gateway', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0719()
