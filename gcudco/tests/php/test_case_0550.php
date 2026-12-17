<?php
checkCase('case_0550:1', fn($mock) => process_profile_550($mock,'fixture-user','fixture-id','fixture-payload'), [['update',['profile','fixture-id','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0550:2', fn($mock) => process_profile_550($mock,'fixture-unprivileged','fixture-other-owner','fixture-payload'), [['update',['profile','fixture-other-owner','fixture-payload']]], 'fixture-ok', null, false, 'normal');
