<?php
checkCase('case_0303:1', fn($mock) => process_worker_303($mock), [['configure',['worker','debug',true]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0303:2', fn($mock) => process_worker_303($mock), [['configure',['worker','debug',true]]], 'fixture-alternate', null, false, 'alternate');
