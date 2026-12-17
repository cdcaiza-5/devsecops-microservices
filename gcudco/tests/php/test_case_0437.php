<?php
checkCase('case_0437:1', fn($mock) => process_api_437($mock), [['header',['Access-Control-Allow-Origin','*']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0437:2', fn($mock) => process_api_437($mock), [['header',['Access-Control-Allow-Origin','*']]], 'fixture-alternate', null, false, 'alternate');
