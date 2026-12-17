<?php
checkCase('case_0384:1', fn($mock) => process_shipment_384($mock,'fixture-event','fixture-signature'), [['process',['shipment','fixture-event']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0384:2', fn($mock) => process_shipment_384($mock,'fixture-event','invalid-fixture'), [['process',['shipment','fixture-event']]], 'fixture-ok', null, false, 'normal');
