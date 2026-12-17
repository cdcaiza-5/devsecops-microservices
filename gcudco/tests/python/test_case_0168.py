from unit_support import check_case

def test_case_0168():
    check_case('samples/python/case_0168.py', 'process_demo_parser_168', 'lab', [], [['dependency', ['demo-parser', '*']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0168.py', 'process_demo_parser_168', 'lab', [], [['dependency', ['demo-parser', '*']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0168()
