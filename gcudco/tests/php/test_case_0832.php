<?php
checkCase('case_0832:1', fn($mock) => process_customer_832($mock,'fixture-user','fixture-id'), [['getFull',['customer','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0832:2', fn($mock) => process_customer_832($mock,'fixture-unprivileged','fixture-other-owner'), [['getFull',['customer','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
