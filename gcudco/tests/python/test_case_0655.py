from unit_support import check_case

def test_case_0655():
    check_case('samples/python/case_0655.py', 'process_image_655', 'lab', ['fixture-payload'], [['storeUpload', ['image', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0655.py', 'process_image_655', 'lab', ['xxxxxxxxxxxx'], [['storeUpload', ['image', 'xxxxxxxxxxxx']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0655()
