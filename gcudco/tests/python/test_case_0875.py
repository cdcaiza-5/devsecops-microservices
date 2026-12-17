from unit_support import check_case

def test_case_0875():
    check_case('samples/python/case_0875.py', 'process_export_875', 'lab', ['fixture.txt'], [['read', ['fixtures/fixture.txt']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0875.py', 'process_export_875', 'lab', ['unlisted-fixture.txt'], [['read', ['fixtures/unlisted-fixture.txt']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0875()
