<?php
checkCase('case_0017:1', fn($mock) => process_profile_17($mock,'fixture-payload'), [['save',['profile','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0017:2', fn($mock) => process_profile_17($mock,'fixture-payload'), [['save',['profile','fixture-payload']]], true, null, false, 'throw');
