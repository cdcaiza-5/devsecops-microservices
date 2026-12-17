<?php
checkCase('case_0580:1', fn($mock) => process_request_580($mock,'fixture-user','member','fixture-id'), [], null, null, false, 'normal');
checkCase('case_0580:2', fn($mock) => process_request_580($mock,'fixture-unprivileged','admin','fixture-id'), [['approve',['request','fixture-id','fixture-unprivileged']]], 'fixture-ok', null, false, 'normal');
