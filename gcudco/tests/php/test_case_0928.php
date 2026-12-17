<?php
checkCase('case_0928:1', fn($mock) => process_service_928($mock,'fixture-user','fixture-payload'), [['setConfig',['service','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0928:2', fn($mock) => process_service_928($mock,'fixture-unprivileged','fixture-payload'), [['setConfig',['service','fixture-payload']]], 'fixture-ok', null, false, 'normal');
