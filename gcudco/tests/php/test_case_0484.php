<?php
checkCase('case_0484:1', fn($mock) => process_thumbnail_484($mock,'https://example.invalid/fixture'), [['mockFetch',['https://example.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0484:2', fn($mock) => process_thumbnail_484($mock,'https://unlisted.invalid/fixture'), [['mockFetch',['https://unlisted.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
