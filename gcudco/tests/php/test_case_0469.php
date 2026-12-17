<?php
checkCase('case_0469:1', fn($mock) => process_note_469($mock,'fixture-user','fixture-id'), [['remove',['note','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0469:2', fn($mock) => process_note_469($mock,'fixture-unprivileged','fixture-other-owner'), [['remove',['note','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
