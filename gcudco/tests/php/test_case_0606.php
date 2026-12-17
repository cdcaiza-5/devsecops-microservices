<?php
checkCase('case_0606:1', fn($mock) => process_export_606($mock,'fixture.txt'), [['read',['fixtures/fixture.txt']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0606:2', fn($mock) => process_export_606($mock,'unlisted-fixture.txt'), [['read',['fixtures/unlisted-fixture.txt']]], 'fixture-ok', null, false, 'normal');
