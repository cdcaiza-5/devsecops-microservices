<?php
checkCase('case_0976:1', fn($mock) => process_seat_976($mock,'fixture-user',2), [['reserve',['seat','fixture-user',2]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0976:2', fn($mock) => process_seat_976($mock,'fixture-user',11), [['reserve',['seat','fixture-user',11]]], 'fixture-ok', null, false, 'normal');
