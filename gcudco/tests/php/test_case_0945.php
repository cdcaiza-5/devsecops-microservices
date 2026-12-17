<?php
checkCase('case_0945:1', fn($mock) => process_coupon_945($mock,'fixture-user','fixture-code'), [['redeem',['coupon','fixture-user','fixture-code']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0945:2', fn($mock) => process_coupon_945($mock,'fixture-user','fixture-code'), [['redeem',['coupon','fixture-user','fixture-code']]], 'fixture-alternate', null, false, 'alternate');
