<?php
checkCase('case_0855:1', fn($mock) => process_shipping_855($mock,'fixture-payload'), [['save',['shipping','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0855:2', fn($mock) => process_shipping_855($mock,'invalid-fixture'), [['save',['shipping','invalid-fixture']]], 'fixture-ok', null, false, 'normal');
