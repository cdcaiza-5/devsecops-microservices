<?php
checkCase('case_0876:1', fn($mock) => process_application_876($mock,'fixture-user','fixture-id',true), [['setField',['application','fixture-id','approved',true]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0876:2', fn($mock) => process_application_876($mock,'fixture-user','fixture-id',true), [['setField',['application','fixture-id','approved',true]]], 'fixture-ok', null, false, 'normal');
