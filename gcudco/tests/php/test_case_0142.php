<?php
checkCase('case_0142:1', fn($mock) => process_marketplace_142($mock,'fixture-user',10), [['checkout',['marketplace','fixture-user',10]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0142:2', fn($mock) => process_marketplace_142($mock,'fixture-user',1), [['checkout',['marketplace','fixture-user',1]]], 'fixture-ok', null, false, 'normal');
