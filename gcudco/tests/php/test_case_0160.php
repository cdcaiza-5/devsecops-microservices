<?php
checkCase('case_0160:1', fn($mock) => process_handler_160($mock,'fixture-error'), [['response',[500,'fixture-error']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0160:2', fn($mock) => process_handler_160($mock,'synthetic-internal-detail'), [['response',[500,'synthetic-internal-detail']]], 'fixture-ok', null, false, 'normal');
