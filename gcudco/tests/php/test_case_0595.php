<?php
checkCase('case_0595:1', fn($mock) => process_invoice_595($mock,'fixture-user','fixture-id'), [['get',['invoice','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0595:2', fn($mock) => process_invoice_595($mock,'fixture-unprivileged','fixture-other-owner'), [['get',['invoice','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
