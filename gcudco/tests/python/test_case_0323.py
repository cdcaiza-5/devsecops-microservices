from unit_support import check_case

def test_case_0323():
    check_case('samples/python/case_0323.py', 'process_partner_323', None, ['fixture-payload'], [], '<div>fixture-payload</div>', None, False, 'normal')
    check_case('samples/python/case_0323.py', 'process_partner_323', None, ['<fixture>'], [], '<div><fixture></div>', None, False, 'normal')

if __name__ == "__main__":
    test_case_0323()
