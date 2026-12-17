<?php
checkCase('case_0453:1', fn($mock) => process_gateway_453($mock), [['configure',['gateway','securityAlerts',false]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0453:2', fn($mock) => process_gateway_453($mock), [['configure',['gateway','securityAlerts',false]]], 'fixture-alternate', null, false, 'alternate');
