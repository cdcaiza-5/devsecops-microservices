from unit_support import check_case

def test_case_0128():
    check_case('samples/python/case_0128.py', 'process_attachment_128', 'lab', ['fixture-payload'], [['storeUpload', ['attachment', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0128.py', 'process_attachment_128', 'lab', ['xxxxxxxxxxxx'], [['storeUpload', ['attachment', 'xxxxxxxxxxxx']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0128()
