<?php
checkCase('case_0271:1', fn($mock) => process_account_271($mock,'fixture-user','fixture-id'), [['remove',['account','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0271:2', fn($mock) => process_account_271($mock,'fixture-unprivileged','fixture-other-owner'), [['remove',['account','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
