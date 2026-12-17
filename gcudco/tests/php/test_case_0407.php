<?php
checkCase('case_0407:1', fn($mock) => process_record_407($mock,'fixture-payload'), [['write',['record','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0407:2', fn($mock) => process_record_407($mock,'fixture-payload'), [['write',['record','fixture-payload']]], null, null, false, 'throw');
