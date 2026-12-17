<?php
checkCase('case_0851:1', fn($mock) => process_staff_851($mock,'fixture-user','fixture-password'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0851:2', fn($mock) => process_staff_851($mock,'fixture-user','incorrect-fixture'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
