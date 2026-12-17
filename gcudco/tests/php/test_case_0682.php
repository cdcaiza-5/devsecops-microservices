<?php
checkCase('case_0682:1', fn($mock) => process_preview_682($mock,'https://example.invalid/fixture'), [['mockFetch',['https://example.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0682:2', fn($mock) => process_preview_682($mock,'https://unlisted.invalid/fixture'), [['mockFetch',['https://unlisted.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
