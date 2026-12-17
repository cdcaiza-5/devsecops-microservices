<?php
checkCase('case_0355:1', fn($mock) => process_portal_355($mock,'fixture-user','training-pass'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0355:2', fn($mock) => process_portal_355($mock,'fixture-user','incorrect-fixture'), [], null, null, false, 'normal');
