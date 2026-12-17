<?php
checkCase('case_0951:1', fn($mock) => process_demo_client_951($mock), [['dependency',['demo-client','*']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0951:2', fn($mock) => process_demo_client_951($mock), [['dependency',['demo-client','*']]], 'fixture-alternate', null, false, 'alternate');
