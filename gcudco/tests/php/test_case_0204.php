<?php
checkCase('case_0204:1', fn($mock) => process_signout_204($mock,'fixture-session'), [['redirect',['signout']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0204:2', fn($mock) => process_signout_204($mock,'fixture-session'), [['redirect',['signout']]], 'fixture-alternate', null, false, 'alternate');
