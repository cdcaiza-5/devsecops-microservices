<?php
checkCase('case_0627:1', fn($mock) => process_expense_627($mock,'fixture-user','fixture-id'), [['approve',['expense','fixture-id','fixture-user']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0627:2', fn($mock) => process_expense_627($mock,'fixture-user','fixture-id'), [['approve',['expense','fixture-id','fixture-user']]], 'fixture-alternate', null, false, 'alternate');
