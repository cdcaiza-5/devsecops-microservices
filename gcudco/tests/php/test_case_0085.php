<?php
checkCase('case_0085:1', fn($mock) => process_backend_85($mock), [['deploy',['backend','unknown']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0085:2', fn($mock) => process_backend_85($mock), [['deploy',['backend','unknown']]], 'fixture-alternate', null, false, 'alternate');
