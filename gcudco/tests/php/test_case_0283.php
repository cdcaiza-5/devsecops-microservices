<?php
checkCase('case_0283:1', fn($mock) => process_reference_283($mock,'https://example.invalid/fixture'), [['mockFollow',['https://example.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0283:2', fn($mock) => process_reference_283($mock,'https://unlisted.invalid/fixture'), [['mockFollow',['https://unlisted.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
