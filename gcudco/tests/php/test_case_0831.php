<?php
checkCase('case_0831:1', fn($mock) => process_search_831($mock,'fixture-error'), [['response',[500,'fixture-error']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0831:2', fn($mock) => process_search_831($mock,'synthetic-internal-detail'), [['response',[500,'synthetic-internal-detail']]], 'fixture-ok', null, false, 'normal');
