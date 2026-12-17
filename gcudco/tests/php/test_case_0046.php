<?php
checkCase('case_0046:1', fn($mock) => process_expense_46($mock,'fixture-user','fixture-id',true), [['setField',['expense','fixture-id','approved',true]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0046:2', fn($mock) => process_expense_46($mock,'fixture-user','fixture-id',true), [['setField',['expense','fixture-id','approved',true]]], 'fixture-ok', null, false, 'normal');
