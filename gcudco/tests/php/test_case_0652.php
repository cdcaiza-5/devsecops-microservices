<?php
checkCase('case_0652:1', fn($mock) => process_policy_652($mock,'fixture-user','fixture-id'), [['remove',['policy','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0652:2', fn($mock) => process_policy_652($mock,'fixture-unprivileged','fixture-other-owner'), [['remove',['policy','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
