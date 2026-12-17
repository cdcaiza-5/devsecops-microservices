<?php
checkCase('case_0689:1', fn($mock) => process_cart_689($mock,'fixture-user',10), [['checkout',['cart','fixture-user',10]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0689:2', fn($mock) => process_cart_689($mock,'fixture-user',1), [['checkout',['cart','fixture-user',1]]], 'fixture-ok', null, false, 'normal');
