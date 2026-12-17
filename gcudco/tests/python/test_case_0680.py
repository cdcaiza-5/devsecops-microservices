from unit_support import check_case

def test_case_0680():
    check_case('samples/python/case_0680.py', 'process_bundle_680', 'lab', ['fixture-artifact'], [['acceptArtifact', ['bundle', 'fixture-artifact']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0680.py', 'process_bundle_680', 'lab', ['unverified-fixture'], [['acceptArtifact', ['bundle', 'unverified-fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0680()
