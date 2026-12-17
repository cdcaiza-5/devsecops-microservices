<?php
checkCase('case_0617:1', fn($mock) => process_session_617($mock,'fixture-user','fixture-password'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0617:2', fn($mock) => process_session_617($mock,'fixture-user','incorrect-fixture'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
