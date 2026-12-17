<?php
checkCase('case_0419:1', fn($mock) => process_ticket_419($mock,'fixture-user',2), [['reserve',['ticket','fixture-user',2]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0419:2', fn($mock) => process_ticket_419($mock,'fixture-user',11), [['reserve',['ticket','fixture-user',11]]], 'fixture-ok', null, false, 'normal');
