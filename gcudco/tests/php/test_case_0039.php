<?php
checkCase('case_0039:1', fn($mock) => process_products_39($mock,3), [['page',['products',3]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0039:2', fn($mock) => process_products_39($mock,11), [['page',['products',11]]], 'fixture-ok', null, false, 'normal');
