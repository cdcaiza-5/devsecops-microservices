<?php
checkCase('case_0474:1', fn($mock) => process_logs_474($mock,'fixture-user'), [['exportAll',['logs']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0474:2', fn($mock) => process_logs_474($mock,'fixture-user'), [['exportAll',['logs']]], 'fixture-alternate', null, false, 'alternate');
