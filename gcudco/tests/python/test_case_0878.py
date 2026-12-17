from unit_support import check_case

def test_case_0878():
    check_case('samples/python/case_0878.py', 'process_books_878', 'db', ['fixture-value'], [['query', ["SELECT * FROM books WHERE label = 'fixture-value'"]]], 'fixture-ok', None, False, 'normal')
    check_case('samples/python/case_0878.py', 'process_books_878', 'db', ["O'Neil"], [['query', ["SELECT * FROM books WHERE label = 'O'Neil'"]]], 'fixture-ok', None, False, 'normal')

if __name__ == "__main__":
    test_case_0878()
