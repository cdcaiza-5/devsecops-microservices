<?php
checkCase('case_0641:1', fn($mock) => process_order_641($mock,'fixture-tenant'), [['all',['order']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0641:2', fn($mock) => process_order_641($mock,'fixture-other-tenant'), [['all',['order']]], 'fixture-ok', null, false, 'normal');
