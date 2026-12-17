<?php
checkCase('case_0581:1', fn($mock) => process_update_581($mock,'fixture-payload','fixture-signature'), [['apply',['update','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0581:2', fn($mock) => process_update_581($mock,'fixture-payload','invalid-fixture'), [['apply',['update','fixture-payload']]], 'fixture-ok', null, false, 'normal');
