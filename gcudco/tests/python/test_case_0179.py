from unit_support import check_case

def test_case_0179():
    check_case('samples/python/case_0179.py', 'process_gateway_179', 'lab', [], [['configure', ['gateway', 'securityAlerts', False]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0179.py', 'process_gateway_179', 'lab', [], [['configure', ['gateway', 'securityAlerts', False]]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0179()
