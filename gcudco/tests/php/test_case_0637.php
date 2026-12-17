<?php
checkCase('case_0637:1', fn($mock) => process_partner_637($mock,'fixture-user','fixture-payload'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0637:2', fn($mock) => process_partner_637($mock,'fixture-user','unverified-fixture'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
