<?php
checkCase('case_0439:1', fn($mock) => process_reward_439($mock,'fixture-user','fixture@example.invalid'), [['referral',['reward','fixture-user','fixture@example.invalid']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0439:2', fn($mock) => process_reward_439($mock,'fixture-user','fixture@example.invalid'), [['referral',['reward','fixture-user','fixture@example.invalid']]], 'fixture-alternate', null, false, 'alternate');
