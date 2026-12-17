<?php
checkCase('case_0760:1', fn($mock) => process_resource_760($mock,'https://example.invalid/fixture'), [['mockFollow',['https://example.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0760:2', fn($mock) => process_resource_760($mock,'https://unlisted.invalid/fixture'), [['mockFollow',['https://unlisted.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
