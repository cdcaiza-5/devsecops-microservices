<?php
checkCase('case_0297:1', fn($mock) => process_console_297($mock), [['configure',['console','password','training-default']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0297:2', fn($mock) => process_console_297($mock), [['configure',['console','password','training-default']]], 'fixture-alternate', null, false, 'alternate');
