<?php
checkCase('case_0358:1', fn($mock) => process_account_358($mock,'fixture-payload'), [['cache',['account','fixture-payload','public']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0358:2', fn($mock) => process_account_358($mock,'fixture-payload'), [['cache',['account','fixture-payload','public']]], 'fixture-alternate', null, false, 'alternate');
