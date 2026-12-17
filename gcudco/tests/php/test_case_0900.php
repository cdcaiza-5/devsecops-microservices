<?php
checkCase('case_0900:1', fn($mock) => process_login_900($mock,'fixture-user','fixture-password'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0900:2', fn($mock) => process_login_900($mock,'fixture-user','incorrect-fixture'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
