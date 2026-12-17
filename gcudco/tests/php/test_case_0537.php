<?php
checkCase('case_0537:1', fn($mock) => process_worker_537($mock,'https://example.invalid/fixture'), [['register',['worker','https://example.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0537:2', fn($mock) => process_worker_537($mock,'https://unlisted.invalid/fixture'), [['register',['worker','https://unlisted.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
