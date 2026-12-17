<?php
checkCase('case_0201:1', fn($mock) => process_worker_201($mock), [['configure',['worker','password','training-default']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0201:2', fn($mock) => process_worker_201($mock), [['configure',['worker','password','training-default']]], 'fixture-alternate', null, false, 'alternate');
