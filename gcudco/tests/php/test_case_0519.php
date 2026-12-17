<?php
checkCase('case_0519:1', fn($mock) => process_booking_519($mock,'fixture-user',10), [['checkout',['booking','fixture-user',10]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0519:2', fn($mock) => process_booking_519($mock,'fixture-user',1), [['checkout',['booking','fixture-user',1]]], 'fixture-ok', null, false, 'normal');
