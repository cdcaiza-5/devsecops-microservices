<?php
checkCase('case_0416:1', fn($mock) => process_federation_416($mock,'fixture-user','fixture-payload'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0416:2', fn($mock) => process_federation_416($mock,'fixture-user','unverified-fixture'), [['issueSession',['fixture-user']]], 'fixture-ok', null, false, 'normal');
