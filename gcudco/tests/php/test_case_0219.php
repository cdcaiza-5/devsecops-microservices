<?php
checkCase('case_0219:1', fn($mock) => process_users_219($mock), [['route',['users','v0',true]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0219:2', fn($mock) => process_users_219($mock), [['route',['users','v0',true]]], 'fixture-alternate', null, false, 'alternate');
