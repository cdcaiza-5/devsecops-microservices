<?php
checkCase('case_0926:1', fn($mock) => process_recovery_926($mock,'fixture-user','fixture-token','fixture-new'), [['changePassword',['fixture-user','fixture-new']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0926:2', fn($mock) => process_recovery_926($mock,'fixture-user','invalid-fixture','fixture-new'), [['changePassword',['fixture-user','fixture-new']]], 'fixture-ok', null, false, 'normal');
