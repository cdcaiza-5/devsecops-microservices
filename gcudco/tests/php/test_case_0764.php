<?php
checkCase('case_0764:1', fn($mock) => process_auth_764($mock,'fixture-user','fixture-password'), [['verifyPassword',['fixture-user','fixture-password']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0764:2', fn($mock) => process_auth_764($mock,'fixture-user','fixture-password'), [['verifyPassword',['fixture-user','fixture-password']]], 'fixture-alternate', null, false, 'alternate');
