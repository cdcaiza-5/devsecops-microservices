<?php
checkCase('case_0068:1', fn($mock) => process_seat_68($mock,'fixture-user',2), [['purchase',['seat','fixture-user',2]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0068:2', fn($mock) => process_seat_68($mock,'fixture-user',2), [['purchase',['seat','fixture-user',2]]], 'fixture-alternate', null, false, 'alternate');
