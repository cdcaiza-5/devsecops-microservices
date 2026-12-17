<?php
checkCase('case_0058:1', fn($mock) => process_checkout_58($mock,'fixture-error'), [['response',[500,'fixture-error']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0058:2', fn($mock) => process_checkout_58($mock,'synthetic-internal-detail'), [['response',[500,'synthetic-internal-detail']]], 'fixture-ok', null, false, 'normal');
