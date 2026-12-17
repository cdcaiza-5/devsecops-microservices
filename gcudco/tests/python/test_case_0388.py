from unit_support import check_case

def test_case_0388():
    check_case('samples/python/case_0388.py', 'process_shipping_388', 'lab', ['fixture-payload'], [['save', ['shipping', 'fixture-payload']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0388.py', 'process_shipping_388', 'lab', ['invalid-fixture'], [['save', ['shipping', 'invalid-fixture']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0388()
