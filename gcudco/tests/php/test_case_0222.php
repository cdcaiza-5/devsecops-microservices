<?php
checkCase('case_0222:1', fn($mock) => process_transactions_222($mock,'fixture-user'), [['exportAll',['transactions']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0222:2', fn($mock) => process_transactions_222($mock,'fixture-user'), [['exportAll',['transactions']]], 'fixture-alternate', null, false, 'alternate');
