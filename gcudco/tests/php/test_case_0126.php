<?php
checkCase('case_0126:1', fn($mock) => process_signin_126($mock,'fixture-user','fixture-password'), [['verifyPassword',['fixture-user','fixture-password']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0126:2', fn($mock) => process_signin_126($mock,'fixture-user','fixture-password'), [['verifyPassword',['fixture-user','fixture-password']]], 'fixture-alternate', null, false, 'alternate');
