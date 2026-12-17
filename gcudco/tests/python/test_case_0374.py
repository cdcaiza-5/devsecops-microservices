from unit_support import check_case

def test_case_0374():
    check_case('samples/python/case_0374.py', 'process_attachment_374', 'lab', ['fixture.txt'], [['read', ['fixtures/fixture.txt']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0374.py', 'process_attachment_374', 'lab', ['unlisted-fixture.txt'], [['read', ['fixtures/unlisted-fixture.txt']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0374()
