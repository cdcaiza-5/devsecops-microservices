<?php
checkCase('case_0825:1', fn($mock) => process_leave_825($mock,'fixture-user','fixture-id'), [['approve',['leave','fixture-id','fixture-user']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0825:2', fn($mock) => process_leave_825($mock,'fixture-user','fixture-id'), [['approve',['leave','fixture-id','fixture-user']]], 'fixture-alternate', null, false, 'alternate');
