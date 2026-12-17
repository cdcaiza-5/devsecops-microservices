<?php
checkCase('case_0466:1', fn($mock) => process_auth_466($mock), [['configure',['auth','securityAlerts',false]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0466:2', fn($mock) => process_auth_466($mock), [['configure',['auth','securityAlerts',false]]], 'fixture-alternate', null, false, 'alternate');
