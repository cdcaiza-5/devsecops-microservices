<?php
checkCase('case_0322:1', fn($mock) => process_logout_322($mock,'fixture-session'), [['redirect',['logout']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0322:2', fn($mock) => process_logout_322($mock,'fixture-session'), [['redirect',['logout']]], 'fixture-alternate', null, false, 'alternate');
