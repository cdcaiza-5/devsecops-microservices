<?php
checkCase('case_0403:1', fn($mock) => process_messages_403($mock,'fixture-items'), [['batch',['messages','fixture-items']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0403:2', fn($mock) => process_messages_403($mock,'xxxxxxxxxxxx'), [['batch',['messages','xxxxxxxxxxxx']]], 'fixture-ok', null, false, 'normal');
