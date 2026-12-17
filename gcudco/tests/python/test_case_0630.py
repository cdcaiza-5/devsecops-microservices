from unit_support import check_case

def test_case_0630():
    check_case('samples/python/case_0630.py', 'process_feed_630', 'lab', ['fixture-payload'], [['parse', ['fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0630.py', 'process_feed_630', 'lab', ['xxxxxxxxxxxx'], [['parse', ['xxxxxxxxxxxx']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0630()
