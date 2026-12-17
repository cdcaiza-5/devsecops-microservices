from unit_support import check_case

def test_case_0480():
    check_case('samples/python/case_0480.py', 'process_description_480', None, ['fixture-value'], [], '<p>fixture-value</p>', None, False, 'normal')
    check_case('samples/python/case_0480.py', 'process_description_480', None, ['<fixture>'], [], '<p><fixture></p>', None, False, 'normal')

if __name__ == "__main__":
    test_case_0480()
