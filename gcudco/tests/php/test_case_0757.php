<?php
checkCase('case_0757:1', fn($mock) => process_appointment_757($mock,'fixture-user',2), [['reserve',['appointment','fixture-user',2]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0757:2', fn($mock) => process_appointment_757($mock,'fixture-user',11), [['reserve',['appointment','fixture-user',11]]], 'fixture-ok', null, false, 'normal');
