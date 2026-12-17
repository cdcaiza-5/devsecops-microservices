<?php
checkCase('case_0137:1', fn($mock) => process_products_137($mock,'fixture-value'), [['query',['SELECT * FROM products WHERE label = \'fixture-value\'']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0137:2', fn($mock) => process_products_137($mock,'O\'Neil'), [['query',['SELECT * FROM products WHERE label = \'O\'Neil\'']]], 'fixture-ok', null, false, 'normal');
