<?php
checkCase('case_0302:1', fn($mock) => process_catalog_302($mock,'https://example.invalid/fixture'), [['mockImport',['https://example.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0302:2', fn($mock) => process_catalog_302($mock,'https://unlisted.invalid/fixture'), [['mockImport',['https://unlisted.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
