<?php
checkCase('case_0503:1', fn($mock) => process_signin_503($mock,'fixture-user','fixture-password'), [['verifyPassword',['fixture-user','fixture-password']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0503:2', fn($mock) => process_signin_503($mock,'fixture-user','fixture-password'), [['verifyPassword',['fixture-user','fixture-password']]], 'fixture-alternate', null, false, 'alternate');
