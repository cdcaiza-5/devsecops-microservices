<?php
checkCase('case_0199:1', fn($mock) => process_wallet_199($mock,'fixture-user',5), [['credit',['wallet','fixture-user',5]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0199:2', fn($mock) => process_wallet_199($mock,'fixture-user',-1), [['credit',['wallet','fixture-user',-1]]], 'fixture-ok', null, false, 'normal');
