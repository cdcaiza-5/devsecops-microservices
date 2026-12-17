from unit_support import check_case

def test_case_0648():
    check_case('samples/python/case_0648.py', 'process_export_648', 'lab', ['fixture-user', 'fixture-id'], [['download', ['export', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0648.py', 'process_export_648', 'lab', ['fixture-unprivileged', 'fixture-other-owner'], [['download', ['export', 'fixture-other-owner']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0648()
