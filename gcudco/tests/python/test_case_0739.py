from unit_support import check_case

def test_case_0739():
    check_case('samples/python/case_0739.py', 'process_auth_739', 'lab', [], [['configure', ['auth', 'securityAlerts', False]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0739.py', 'process_auth_739', 'lab', [], [['configure', ['auth', 'securityAlerts', False]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0739()
