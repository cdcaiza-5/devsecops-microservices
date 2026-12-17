<?php
checkCase('case_0391:1', fn($mock) => process_invoice_391($mock,'fixture-user','fixture-id'), [['get',['invoice','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0391:2', fn($mock) => process_invoice_391($mock,'fixture-unprivileged','fixture-other-owner'), [['get',['invoice','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
