<?php
checkCase('case_0865:1', fn($mock) => process_api_865($mock,'fixture-payload'), [['response',[200,'fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0865:2', fn($mock) => process_api_865($mock,'fixture-payload'), [['response',[200,'fixture-payload']]], 'fixture-alternate', null, false, 'alternate');
