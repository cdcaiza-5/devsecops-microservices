from unit_support import check_case

def test_case_0692():
    check_case('samples/python/case_0692.py', 'process_plugin_692', 'lab', ['fixture-artifact'], [['acceptArtifact', ['plugin', 'fixture-artifact']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0692.py', 'process_plugin_692', 'lab', ['unverified-fixture'], [['acceptArtifact', ['plugin', 'unverified-fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0692()
