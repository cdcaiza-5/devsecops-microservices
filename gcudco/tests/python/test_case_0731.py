from unit_support import check_case

def test_case_0731():
    check_case('samples/python/case_0731.py', 'process_filter_731', None, ['fixture-value'], [], "<input value='fixture-value'>", None, False, 'normal')
    check_case('samples/python/case_0731.py', 'process_filter_731', None, ["fixture'quote"], [], "<input value='fixture'quote'>", None, False, 'normal')

if __name__ == "__main__":
    test_case_0731()
