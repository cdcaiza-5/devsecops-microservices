<?php
checkCase('case_0243:1', fn($mock) => process_items_243($mock,'fixture-value'), [['query',['SELECT * FROM items ORDER BY fixture-value']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0243:2', fn($mock) => process_items_243($mock,'fixture_unknown'), [['query',['SELECT * FROM items ORDER BY fixture_unknown']]], 'fixture-ok', null, false, 'normal');
