<?php
checkCase('case_0788:1', fn($mock) => process_console_788($mock,'fixture-user','training-pass'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0788:2', fn($mock) => process_console_788($mock,'fixture-user','incorrect-fixture'), [], null, null, false, 'normal');
