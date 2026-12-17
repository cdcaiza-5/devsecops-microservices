<?php
checkCase('case_0846:1', fn($mock) => process_feed_846($mock,'https://example.invalid/fixture'), [['mockImport',['https://example.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0846:2', fn($mock) => process_feed_846($mock,'https://unlisted.invalid/fixture'), [['mockImport',['https://unlisted.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
