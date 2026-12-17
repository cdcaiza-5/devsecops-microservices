<?php
checkCase('case_0676:1', fn($mock) => process_operator_676($mock,'fixture-user','fixture-id','admin'), [['setField',['operator','fixture-id','role','admin']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0676:2', fn($mock) => process_operator_676($mock,'fixture-user','fixture-id','admin'), [['setField',['operator','fixture-id','role','admin']]], 'fixture-ok', null, false, 'normal');
