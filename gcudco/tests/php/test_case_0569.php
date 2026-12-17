<?php
checkCase('case_0569:1', fn($mock) => process_voucher_569($mock,'fixture-user','fixture-code'), [['redeem',['voucher','fixture-user','fixture-code']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0569:2', fn($mock) => process_voucher_569($mock,'fixture-user','fixture-code'), [['redeem',['voucher','fixture-user','fixture-code']]], 'fixture-alternate', null, false, 'alternate');
