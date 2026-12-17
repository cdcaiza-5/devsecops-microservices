<?php
checkCase('case_0956:1', fn($mock) => process_shipment_956($mock,'fixture-id'), [['internalRecord',['shipment','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0956:2', fn($mock) => process_shipment_956($mock,'fixture-id'), [['internalRecord',['shipment','fixture-id']]], 'fixture-alternate', null, false, 'alternate');
