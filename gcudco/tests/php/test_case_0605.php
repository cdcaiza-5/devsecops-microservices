<?php
checkCase('case_0605:1', fn($mock) => process_invite_605($mock,'fixture-user','fixture@example.invalid'), [['referral',['invite','fixture-user','fixture@example.invalid']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0605:2', fn($mock) => process_invite_605($mock,'fixture-user','fixture@example.invalid'), [['referral',['invite','fixture-user','fixture@example.invalid']]], 'fixture-alternate', null, false, 'alternate');
