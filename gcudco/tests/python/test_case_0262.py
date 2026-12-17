from unit_support import check_case

def test_case_0262():
    check_case('samples/python/case_0262.py', 'process_authors_262', 'db', ['fixture-value'], [['query', ["SELECT * FROM authors WHERE name LIKE '%fixture-value%'"]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0262.py', 'process_authors_262', 'db', ["O'Neil"], [['query', ["SELECT * FROM authors WHERE name LIKE '%O'Neil%'"]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0262()
