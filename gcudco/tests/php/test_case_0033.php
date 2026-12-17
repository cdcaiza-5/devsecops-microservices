<?php
checkCase('case_0033:1', fn($mock) => process_billing_33($mock), [['route',['billing','v0',true]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0033:2', fn($mock) => process_billing_33($mock), [['route',['billing','v0',true]]], 'fixture-alternate', null, false, 'alternate');
