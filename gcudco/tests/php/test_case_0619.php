<?php
checkCase('case_0619:1', fn($mock) => process_partner_619($mock,'fixture-user',10), [['checkout',['partner','fixture-user',10]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0619:2', fn($mock) => process_partner_619($mock,'fixture-user',1), [['checkout',['partner','fixture-user',1]]], 'fixture-ok', null, false, 'normal');
