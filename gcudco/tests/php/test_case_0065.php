<?php
checkCase('case_0065:1', fn($mock) => process_dashboard_65($mock), [['header',['Access-Control-Allow-Origin','*']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0065:2', fn($mock) => process_dashboard_65($mock), [['header',['Access-Control-Allow-Origin','*']]], 'fixture-alternate', null, false, 'alternate');
