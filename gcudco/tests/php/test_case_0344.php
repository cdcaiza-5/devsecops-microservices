<?php
checkCase('case_0344:1', fn($mock) => process_categories_344($mock,'fixture-value'), [['query',['SELECT * FROM categories WHERE name LIKE \'%fixture-value%\'']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0344:2', fn($mock) => process_categories_344($mock,'O\'Neil'), [['query',['SELECT * FROM categories WHERE name LIKE \'%O\'Neil%\'']]], 'fixture-ok', null, false, 'normal');
