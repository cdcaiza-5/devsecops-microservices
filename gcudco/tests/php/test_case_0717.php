<?php
checkCase('case_0717:1', fn($mock) => process_profile_717($mock,'fixture-user','fixture-id','fixture-payload'), [['update',['profile','fixture-id','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0717:2', fn($mock) => process_profile_717($mock,'fixture-user','fixture-id','restricted-field-fixture'), [['update',['profile','fixture-id','restricted-field-fixture']]], 'fixture-ok', null, false, 'normal');
