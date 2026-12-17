<?php
checkCase('case_0233:1', fn($mock) => process_address_233($mock,'fixture-user','fixture-id','fixture-payload'), [['update',['address','fixture-id','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0233:2', fn($mock) => process_address_233($mock,'fixture-unprivileged','fixture-other-owner','fixture-payload'), [['update',['address','fixture-other-owner','fixture-payload']]], 'fixture-ok', null, false, 'normal');
