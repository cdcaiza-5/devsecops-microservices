<?php
checkCase('case_0949:1', fn($mock) => process_payroll_demo_949($mock,'fixture-user'), [['exportAll',['payroll-demo']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0949:2', fn($mock) => process_payroll_demo_949($mock,'fixture-unprivileged'), [['exportAll',['payroll-demo']]], 'fixture-ok', null, false, 'normal');
