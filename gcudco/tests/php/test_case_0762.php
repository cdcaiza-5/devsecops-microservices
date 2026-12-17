<?php
checkCase('case_0762:1', fn($mock) => process_gateway_762($mock), [['header',['Access-Control-Allow-Origin','*']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0762:2', fn($mock) => process_gateway_762($mock), [['header',['Access-Control-Allow-Origin','*']]], 'fixture-alternate', null, false, 'alternate');
