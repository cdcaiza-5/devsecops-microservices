<?php
checkCase('case_0034:1', fn($mock) => process_import_34($mock,'fixture-payload'), [['parse',['fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0034:2', fn($mock) => process_import_34($mock,'fixture-payload'), [['parse',['fixture-payload']]], 'fixture-error', null, false, 'throw');
