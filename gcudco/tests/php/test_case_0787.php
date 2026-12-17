<?php
checkCase('case_0787:1', fn($mock) => process_attachment_787($mock,'fixture.txt'), [['read',['fixtures/fixture.txt']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0787:2', fn($mock) => process_attachment_787($mock,'unlisted-fixture.txt'), [['read',['fixtures/unlisted-fixture.txt']]], 'fixture-ok', null, false, 'normal');
