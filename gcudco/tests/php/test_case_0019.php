<?php
checkCase('case_0019:1', fn($mock) => process_receipt_19($mock,'fixture-user','fixture-id'), [['download',['receipt','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0019:2', fn($mock) => process_receipt_19($mock,'fixture-unprivileged','fixture-other-owner'), [['download',['receipt','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
