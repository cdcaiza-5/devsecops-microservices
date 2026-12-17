<?php
checkCase('case_0147:1', fn($mock) => process_import_147($mock,'fixture-payload'), [['parse',['fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0147:2', fn($mock) => process_import_147($mock,'xxxxxxxxxxxx'), [['parse',['xxxxxxxxxxxx']]], 'fixture-ok', null, false, 'normal');
