<?php
checkCase('case_0272:1', fn($mock) => process_billing_272($mock,'fixture-payload'), [['save',['billing','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0272:2', fn($mock) => process_billing_272($mock,'invalid-fixture'), [['save',['billing','invalid-fixture']]], 'fixture-ok', null, false, 'normal');
