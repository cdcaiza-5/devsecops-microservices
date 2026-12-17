<?php
checkCase('case_0196:1', fn($mock) => process_web_196($mock,'fixture-token'), [['lookupSession',['fixture-token']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0196:2', fn($mock) => process_web_196($mock,'expired-fixture'), [['lookupSession',['expired-fixture']]], 'fixture-ok', null, false, 'normal');
