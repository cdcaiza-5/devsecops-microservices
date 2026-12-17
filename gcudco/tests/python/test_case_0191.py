from unit_support import check_case

def test_case_0191():
    check_case('samples/python/case_0191.py', 'process_team_191', 'lab', ['fixture-user', 'fixture@example.invalid'], [['invite', ['team', 'fixture@example.invalid']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0191.py', 'process_team_191', 'lab', ['fixture-unprivileged', 'fixture@example.invalid'], [['invite', ['team', 'fixture@example.invalid']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0191()
