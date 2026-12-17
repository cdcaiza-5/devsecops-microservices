<?php
checkCase('case_0538:1', fn($mock) => process_session_538($mock,'fixture-token'), [['cookie',['session','fixture-token',false]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0538:2', fn($mock) => process_session_538($mock,'fixture-token'), [['cookie',['session','fixture-token',false]]], 'fixture-alternate', null, false, 'alternate');
