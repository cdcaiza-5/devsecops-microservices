<?php
checkCase('case_0704:1', fn($mock) => process_user_704($mock,'fixture-user','fixture-id','admin'), [['setField',['user','fixture-id','role','admin']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0704:2', fn($mock) => process_user_704($mock,'fixture-user','fixture-id','admin'), [['setField',['user','fixture-id','role','admin']]], 'fixture-ok', null, false, 'normal');
