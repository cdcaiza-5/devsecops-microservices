<?php
checkCase('case_0963:1', fn($mock) => process_authors_963($mock,'fixture-value'), [['query',['SELECT * FROM authors WHERE name LIKE \'%fixture-value%\'']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0963:2', fn($mock) => process_authors_963($mock,'O\'Neil'), [['query',['SELECT * FROM authors WHERE name LIKE \'%O\'Neil%\'']]], 'fixture-ok', null, false, 'normal');
