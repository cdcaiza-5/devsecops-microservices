<?php
checkCase('case_0898:1', fn($mock) => process_gateway_898($mock,'fixture-user','fixture-payload'), [['setConfig',['gateway','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0898:2', fn($mock) => process_gateway_898($mock,'fixture-unprivileged','fixture-payload'), [['setConfig',['gateway','fixture-payload']]], 'fixture-ok', null, false, 'normal');
