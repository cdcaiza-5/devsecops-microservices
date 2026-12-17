<?php
checkCase('case_0174:1', fn($mock) => process_orders_174($mock,'fixture-value'), [['query',['SELECT * FROM orders ORDER BY fixture-value']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0174:2', fn($mock) => process_orders_174($mock,'fixture_unknown'), [['query',['SELECT * FROM orders ORDER BY fixture_unknown']]], 'fixture-ok', null, false, 'normal');
