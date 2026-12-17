<?php
checkCase('case_0471:1', fn($mock) => process_mobile_471($mock,'fixture-token'), [['lookupSession',['fixture-token']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0471:2', fn($mock) => process_mobile_471($mock,'expired-fixture'), [['lookupSession',['expired-fixture']]], 'fixture-ok', null, false, 'normal');
