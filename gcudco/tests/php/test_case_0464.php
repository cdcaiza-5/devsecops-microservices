<?php
checkCase('case_0464:1', fn($mock) => process_employee_464($mock,'fixture-user','fixture-id','fixture-payload'), [['update',['employee','fixture-id','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0464:2', fn($mock) => process_employee_464($mock,'fixture-user','fixture-id','restricted-field-fixture'), [['update',['employee','fixture-id','restricted-field-fixture']]], 'fixture-ok', null, false, 'normal');
