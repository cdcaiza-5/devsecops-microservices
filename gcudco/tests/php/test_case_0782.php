<?php
checkCase('case_0782:1', fn($mock) => process_receipt_782($mock), [['signingKey',['receipt','synthetic-key-123']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0782:2', fn($mock) => process_receipt_782($mock), [['signingKey',['receipt','synthetic-key-123']]], 'fixture-alternate', null, false, 'alternate');
