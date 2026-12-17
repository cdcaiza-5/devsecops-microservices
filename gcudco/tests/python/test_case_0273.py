from unit_support import check_case

def test_case_0273():
    check_case('samples/python/case_0273.py', 'process_template_273', 'lab', ['fixture-artifact'], [['importData', ['template', 'fixture-artifact']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0273.py', 'process_template_273', 'lab', ['unsigned-fixture'], [['importData', ['template', 'unsigned-fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0273()
