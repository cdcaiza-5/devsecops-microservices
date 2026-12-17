<?php
checkCase('case_0475:1', fn($mock) => process_announcement_475($mock,'fixture-user','fixture-id'), [['remove',['announcement','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0475:2', fn($mock) => process_announcement_475($mock,'fixture-unprivileged','fixture-other-owner'), [['remove',['announcement','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
