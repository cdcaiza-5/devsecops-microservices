<?php
checkCase('case_0053:1', fn($mock) => process_stock_53($mock,'fixture-user',2), [['reserve',['stock','fixture-user',2]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0053:2', fn($mock) => process_stock_53($mock,'fixture-user',11), [['reserve',['stock','fixture-user',11]]], 'fixture-ok', null, false, 'normal');
