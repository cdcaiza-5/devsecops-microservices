<?php
checkCase('case_0038:1', fn($mock) => process_member_38($mock,'fixture-user','fixture-password'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0038:2', fn($mock) => process_member_38($mock,'fixture-user','incorrect-fixture'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
