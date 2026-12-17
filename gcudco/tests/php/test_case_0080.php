<?php
checkCase('case_0080:1', fn($mock) => process_settings_80($mock,'fixture-payload'), [['save',['settings','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0080:2', fn($mock) => process_settings_80($mock,'fixture-payload'), [['save',['settings','fixture-payload']]], true, null, false, 'throw');
