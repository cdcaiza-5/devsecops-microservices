<?php
checkCase('case_0961:1', fn($mock) => process_api_key_961($mock,'fixture-secret'), [['save',['api-key','fixture-secret']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0961:2', fn($mock) => process_api_key_961($mock,'synthetic-private'), [['save',['api-key','synthetic-private']]], 'fixture-ok', null, false, 'normal');
