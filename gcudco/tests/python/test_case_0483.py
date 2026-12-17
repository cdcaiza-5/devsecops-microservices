from unit_support import check_case

def test_case_0483():
    check_case('samples/python/case_0483.py', 'process_search_483', None, ['fixture-value'], [], "<input value='fixture-value'>", None, False, 'normal')
    check_case('samples/python/case_0483.py', 'process_search_483', None, ["fixture'quote"], [], "<input value='fixture'quote'>", None, False, 'normal')

if __name__ == "__main__":
    test_case_0483()
