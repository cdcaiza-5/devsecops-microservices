<?php
checkCase('case_0185:1', fn($mock) => process_events_185($mock,3), [['page',['events',3]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0185:2', fn($mock) => process_events_185($mock,11), [['page',['events',11]]], 'fixture-ok', null, false, 'normal');
