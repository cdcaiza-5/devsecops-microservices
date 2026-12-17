<?php
checkCase('case_0686:1', fn($mock) => process_product_686($mock,'fixture-user',2), [['purchase',['product','fixture-user',2]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0686:2', fn($mock) => process_product_686($mock,'fixture-user',2), [['purchase',['product','fixture-user',2]]], 'fixture-alternate', null, false, 'alternate');
