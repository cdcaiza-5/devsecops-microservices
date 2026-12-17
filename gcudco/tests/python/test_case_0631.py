from unit_support import check_case

def test_case_0631():
    check_case('samples/python/case_0631.py', 'process_profile_631', 'lab', ['fixture-user', 'fixture-id', 'fixture-payload'], [['update', ['profile', 'fixture-id', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0631.py', 'process_profile_631', 'lab', ['fixture-user', 'fixture-id', 'restricted-field-fixture'], [['update', ['profile', 'fixture-id', 'restricted-field-fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0631()
