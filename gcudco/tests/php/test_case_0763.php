<?php
checkCase('case_0763:1', fn($mock) => process_account_763($mock,'fixture-user','fixture-code','fixture-new'), [['changePassword',['fixture-user','fixture-new']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0763:2', fn($mock) => process_account_763($mock,'fixture-user','invalid-fixture','fixture-new'), [['changePassword',['fixture-user','fixture-new']]], 'fixture-ok', null, false, 'normal');
