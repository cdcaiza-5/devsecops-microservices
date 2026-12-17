<?php
checkCase('case_0306:1', fn($mock) => process_request_306($mock,'fixture-id'), [['complete',['request','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0306:2', fn($mock) => process_request_306($mock,'fixture-id'), [['complete',['request','fixture-id']]], 'fixture-alternate', null, false, 'alternate');
