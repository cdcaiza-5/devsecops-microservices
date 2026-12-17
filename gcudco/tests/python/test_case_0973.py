from unit_support import check_case

def test_case_0973():
    check_case('samples/python/case_0973.py', 'process_categories_973', 'db', ['fixture-value'], [['query', ["SELECT * FROM categories WHERE name LIKE '%fixture-value%'"]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0973.py', 'process_categories_973', 'db', ["O'Neil"], [['query', ["SELECT * FROM categories WHERE name LIKE '%O'Neil%'"]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0973()
