<?php
checkCase('case_0812:1', fn($mock) => process_portal_812($mock,'fixture-payload'), [['response',[200,'fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0812:2', fn($mock) => process_portal_812($mock,'fixture-payload'), [['response',[200,'fixture-payload']]], 'fixture-alternate', null, false, 'alternate');
