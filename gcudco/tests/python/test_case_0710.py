from unit_support import check_case

def test_case_0710():
    check_case('samples/python/case_0710.py', 'process_policy_710', 'lab', ['fixture-payload'], [['setConfig', ['policy', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0710.py', 'process_policy_710', 'lab', ['untrusted-fixture'], [['setConfig', ['policy', 'untrusted-fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0710()
