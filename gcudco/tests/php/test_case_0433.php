<?php
checkCase('case_0433:1', fn($mock) => process_invoice_433($mock,'fixture-user','fixture-id'), [['authorized',['fixture-user','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0433:2', fn($mock) => process_invoice_433($mock,'fixture-user','fixture-id'), [['authorized',['fixture-user','fixture-id']]], true, null, false, 'throw');
