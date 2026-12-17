<?php
checkCase('case_0020:1', fn($mock) => process_document_20($mock,'https://example.invalid/fixture'), [['mockProxy',['https://example.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0020:2', fn($mock) => process_document_20($mock,'https://unlisted.invalid/fixture'), [['mockProxy',['https://unlisted.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
