<?php
checkCase('case_0789:1', fn($mock) => process_policy_789($mock,'fixture-user','fixture-id'), [['remove',['policy','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0789:2', fn($mock) => process_policy_789($mock,'fixture-user','fixture-id'), [['remove',['policy','fixture-id']]], 'fixture-alternate', null, false, 'alternate');
