<?php
checkCase('case_0845:1', fn($mock) => process_console_845($mock,'fixture-user','fixture-password'), [['verifyPassword',['fixture-user','fixture-password']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0845:2', fn($mock) => process_console_845($mock,'fixture-user','fixture-password'), [['verifyPassword',['fixture-user','fixture-password']]], 'fixture-alternate', null, false, 'alternate');
