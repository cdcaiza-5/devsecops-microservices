from unit_support import check_case

def test_case_0570():
    check_case('samples/python/case_0570.py', 'process_ticket_570', 'lab', ['fixture-user', 2], [['reserve', ['ticket', 'fixture-user', 2]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0570.py', 'process_ticket_570', 'lab', ['fixture-user', 11], [['reserve', ['ticket', 'fixture-user', 11]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0570()
