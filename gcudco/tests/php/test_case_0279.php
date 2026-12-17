<?php
checkCase('case_0279:1', fn($mock) => process_account_279($mock,'fixture-id'), [['internalRecord',['account','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0279:2', fn($mock) => process_account_279($mock,'fixture-id'), [['internalRecord',['account','fixture-id']]], 'fixture-alternate', null, false, 'alternate');
