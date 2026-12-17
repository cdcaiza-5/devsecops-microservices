<?php
checkCase('case_0114:1', fn($mock) => process_profile_114($mock,'fixture-payload'), [['cache',['profile','fixture-payload','public']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0114:2', fn($mock) => process_profile_114($mock,'fixture-payload'), [['cache',['profile','fixture-payload','public']]], 'fixture-alternate', null, false, 'alternate');
