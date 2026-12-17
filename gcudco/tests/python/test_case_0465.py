from unit_support import check_case

def test_case_0465():
    check_case('samples/python/case_0465.py', 'process_shipment_465', 'lab', ['fixture-id'], [['internalRecord', ['shipment', 'fixture-id']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0465.py', 'process_shipment_465', 'lab', ['fixture-id'], [['internalRecord', ['shipment', 'fixture-id']]], 'fixture-alternate', None, False, 'alternate')

if __name__ == "__main__":
    test_case_0465()
