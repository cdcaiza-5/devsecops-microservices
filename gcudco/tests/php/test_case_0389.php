<?php
checkCase('case_0389:1', fn($mock) => process_refund_389($mock,'fixture-id'), [['complete',['refund','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0389:2', fn($mock) => process_refund_389($mock,'fixture-id'), [['complete',['refund','fixture-id']]], 'fixture-alternate', null, false, 'alternate');
