<?php
checkCase('case_0158:1', fn($mock) => process_member_158($mock,'fixture-user','fixture-code','fixture-new'), [['changePassword',['fixture-user','fixture-new']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0158:2', fn($mock) => process_member_158($mock,'fixture-user','invalid-fixture','fixture-new'), [['changePassword',['fixture-user','fixture-new']]], 'fixture-ok', null, false, 'normal');
