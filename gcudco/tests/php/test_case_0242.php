<?php
checkCase('case_0242:1', fn($mock) => process_member_242($mock,'fixture-user','fixture-id'), [['getFull',['member','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0242:2', fn($mock) => process_member_242($mock,'fixture-unprivileged','fixture-other-owner'), [['getFull',['member','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
