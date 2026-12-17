<?php
checkCase('case_0107:1', fn($mock) => process_inventory_107($mock), [['header',['Access-Control-Allow-Origin','*']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0107:2', fn($mock) => process_inventory_107($mock), [['header',['Access-Control-Allow-Origin','*']]], 'fixture-alternate', null, false, 'alternate');
