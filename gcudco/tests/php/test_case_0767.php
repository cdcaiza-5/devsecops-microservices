<?php
checkCase('case_0767:1', fn($mock) => process_report_767($mock,'fixture-user','fixture-id'), [['remove',['report','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0767:2', fn($mock) => process_report_767($mock,'fixture-unprivileged','fixture-other-owner'), [['remove',['report','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
