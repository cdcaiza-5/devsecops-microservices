<?php
checkCase('case_0733:1', fn($mock) => process_webhook_733($mock,'https://example.invalid/fixture'), [['mockCallback',['https://example.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0733:2', fn($mock) => process_webhook_733($mock,'https://unlisted.invalid/fixture'), [['mockCallback',['https://unlisted.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
