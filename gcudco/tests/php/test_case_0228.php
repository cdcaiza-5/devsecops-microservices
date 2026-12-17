<?php
checkCase('case_0228:1', fn($mock) => process_gateway_228($mock), [['deploy',['gateway','unknown']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0228:2', fn($mock) => process_gateway_228($mock), [['deploy',['gateway','unknown']]], 'fixture-alternate', null, false, 'alternate');
