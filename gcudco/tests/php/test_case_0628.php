<?php
checkCase('case_0628:1', fn($mock) => process_image_628($mock,'https://example.invalid/fixture'), [['mockProxy',['https://example.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0628:2', fn($mock) => process_image_628($mock,'https://unlisted.invalid/fixture'), [['mockProxy',['https://unlisted.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
