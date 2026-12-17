<?php
checkCase('case_0171:1', fn($mock) => process_books_171($mock,'fixture-value'), [['query',['SELECT * FROM books WHERE label = \'fixture-value\'']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0171:2', fn($mock) => process_books_171($mock,'O\'Neil'), [['query',['SELECT * FROM books WHERE label = \'O\'Neil\'']]], 'fixture-ok', null, false, 'normal');
