<?php
checkCase('case_0335:1', fn($mock) => process_reset_335($mock,'fixture-user','fixture-token','fixture-new'), [['changePassword',['fixture-user','fixture-new']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0335:2', fn($mock) => process_reset_335($mock,'fixture-user','invalid-fixture','fixture-new'), [['changePassword',['fixture-user','fixture-new']]], 'fixture-ok', null, false, 'normal');
