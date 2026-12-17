from unit_support import check_case

def test_case_0743():
    check_case('samples/python/case_0743.py', 'process_service_743', 'lab', ['fixture-user', 'fixture-payload'], [['setConfig', ['service', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0743.py', 'process_service_743', 'lab', ['fixture-unprivileged', 'fixture-payload'], [['setConfig', ['service', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0743()
