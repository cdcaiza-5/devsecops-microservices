<?php
checkCase('case_0216:1', fn($mock) => process_settings_216($mock,'fixture-payload','fixture-signature'), [['apply',['settings','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0216:2', fn($mock) => process_settings_216($mock,'fixture-payload','invalid-fixture'), [['apply',['settings','fixture-payload']]], 'fixture-ok', null, false, 'normal');
