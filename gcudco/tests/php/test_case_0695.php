<?php
checkCase('case_0695:1', fn($mock) => process_records_695($mock,'fixture-items'), [['batch',['records','fixture-items']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0695:2', fn($mock) => process_records_695($mock,'xxxxxxxxxxxx'), [['batch',['records','xxxxxxxxxxxx']]], 'fixture-ok', null, false, 'normal');
