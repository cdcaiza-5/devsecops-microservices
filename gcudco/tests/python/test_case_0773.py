from unit_support import check_case

def test_case_0773():
    check_case('samples/python/case_0773.py', 'process_items_773', 'db', ['fixture-value'], [['query', ['SELECT * FROM items ORDER BY fixture-value']]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0773.py', 'process_items_773', 'db', ['fixture_unknown'], [['query', ['SELECT * FROM items ORDER BY fixture_unknown']]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0773()
