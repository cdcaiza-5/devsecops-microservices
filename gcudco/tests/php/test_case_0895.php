<?php
checkCase('case_0895:1', fn($mock) => process_medical_demo_895($mock,'fixture-user','fixture-id'), [['get',['medical-demo','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0895:2', fn($mock) => process_medical_demo_895($mock,'fixture-unprivileged','fixture-other-owner'), [['get',['medical-demo','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
