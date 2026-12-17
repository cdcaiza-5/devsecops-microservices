<?php
checkCase('case_0218:1', fn($mock) => process_policy_218($mock,'fixture-payload'), [['setConfig',['policy','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0218:2', fn($mock) => process_policy_218($mock,'untrusted-fixture'), [['setConfig',['policy','untrusted-fixture']]], 'fixture-ok', null, false, 'normal');
