<?php
checkCase('case_0675:1', fn($mock) => process_portal_675($mock,'fixture-user','fixture-password'), [['verifyPassword',['fixture-user','fixture-password']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0675:2', fn($mock) => process_portal_675($mock,'fixture-user','fixture-password'), [['verifyPassword',['fixture-user','fixture-password']]], 'fixture-alternate', null, false, 'alternate');
