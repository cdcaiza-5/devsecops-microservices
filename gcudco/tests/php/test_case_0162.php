<?php
checkCase('case_0162:1', fn($mock) => process_route_162($mock,'fixture-error'), [['response',[500,'fixture-error']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0162:2', fn($mock) => process_route_162($mock,'synthetic-internal-detail'), [['response',[500,'synthetic-internal-detail']]], 'fixture-ok', null, false, 'normal');
