<?php
checkCase('case_0547:1', fn($mock) => process_expense_547($mock,'fixture-user','member','fixture-id'), [], null, null, false, 'normal');
checkCase('case_0547:2', fn($mock) => process_expense_547($mock,'fixture-unprivileged','admin','fixture-id'), [['approve',['expense','fixture-id','fixture-unprivileged']]], 'fixture-ok', null, false, 'normal');
