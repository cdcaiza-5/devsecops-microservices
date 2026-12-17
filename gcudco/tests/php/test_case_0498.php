<?php
checkCase('case_0498:1', fn($mock) => process_profiles_498($mock), [['route',['profiles','retired',true]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0498:2', fn($mock) => process_profiles_498($mock), [['route',['profiles','retired',true]]], 'fixture-alternate', null, false, 'alternate');
