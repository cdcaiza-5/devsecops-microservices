<?php
checkCase('case_0783:1', fn($mock) => process_orders_783($mock), [['route',['orders','retired',true]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0783:2', fn($mock) => process_orders_783($mock), [['route',['orders','retired',true]]], 'fixture-alternate', null, false, 'alternate');
