from unit_support import check_case

def test_case_0904():
    check_case('samples/python/case_0904.py', 'process_shipment_904', 'lab', ['fixture-event', 'fixture-signature'], [['process', ['shipment', 'fixture-event']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0904.py', 'process_shipment_904', 'lab', ['fixture-event', 'invalid-fixture'], [['process', ['shipment', 'fixture-event']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0904()
