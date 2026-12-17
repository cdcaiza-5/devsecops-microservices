from unit_support import check_case

def test_case_0849():
    check_case('samples/python/case_0849.py', 'process_medical_demo_849', 'lab', ['fixture-user', 'fixture-id'], [['get', ['medical-demo', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0849.py', 'process_medical_demo_849', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['get', ['medical-demo', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0849()
