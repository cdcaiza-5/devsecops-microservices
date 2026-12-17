<?php
checkCase('case_0270:1', fn($mock) => process_adapter_270($mock,'https://example.invalid/fixture'), [['register',['adapter','https://example.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0270:2', fn($mock) => process_adapter_270($mock,'https://unlisted.invalid/fixture'), [['register',['adapter','https://unlisted.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
