from unit_support import check_case

def test_case_0294():
    check_case('samples/python/case_0294.py', 'process_notification_294', 'lab', ['https://example.invalid/fixture'], [['mockCallback', ['https://example.invalid/fixture']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0294.py', 'process_notification_294', 'lab', ['https://unlisted.invalid/fixture'], [['mockCallback', ['https://unlisted.invalid/fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0294()
