<?php
checkCase('case_0047:1', fn($mock) => process_theme_47($mock,'fixture-payload'), [['setConfig',['theme','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0047:2', fn($mock) => process_theme_47($mock,'untrusted-fixture'), [['setConfig',['theme','untrusted-fixture']]], 'fixture-ok', null, false, 'normal');
