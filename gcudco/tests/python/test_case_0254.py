from unit_support import check_case

def test_case_0254():
    check_case('samples/python/case_0254.py', 'process_module_254', 'lab', ['fixture-report'], [['publish', ['module']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0254.py', 'process_module_254', 'lab', ['failed-fixture'], [['publish', ['module']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0254()
