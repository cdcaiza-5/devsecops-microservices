<?php
checkCase('case_0813:1', fn($mock) => process_receipt_813($mock,'fixture-payload'), [['write',['receipt','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0813:2', fn($mock) => process_receipt_813($mock,'fixture-payload'), [['write',['receipt','fixture-payload']]], null, null, false, 'throw');
