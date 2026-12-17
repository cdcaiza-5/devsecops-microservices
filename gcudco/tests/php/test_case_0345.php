<?php
checkCase('case_0345:1', fn($mock) => process_record_345($mock,'fixture-user','fixture-id'), [['remove',['record','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0345:2', fn($mock) => process_record_345($mock,'fixture-user','fixture-id'), [['remove',['record','fixture-id']]], 'fixture-alternate', null, false, 'alternate');
