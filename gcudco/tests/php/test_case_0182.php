<?php
checkCase('case_0182:1', fn($mock) => process_notification_182($mock,'https://example.invalid/fixture'), [['mockCallback',['https://example.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0182:2', fn($mock) => process_notification_182($mock,'https://unlisted.invalid/fixture'), [['mockCallback',['https://unlisted.invalid/fixture']]], 'fixture-ok', null, false, 'normal');
