<?php
checkCase('case_0688:1', fn($mock) => process_payment_688($mock,'fixture-event','fixture-signature'), [['process',['payment','fixture-event']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0688:2', fn($mock) => process_payment_688($mock,'fixture-event','invalid-fixture'), [['process',['payment','fixture-event']]], 'fixture-ok', null, false, 'normal');
