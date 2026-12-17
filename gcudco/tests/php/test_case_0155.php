<?php
checkCase('case_0155:1', fn($mock) => process_review_155($mock,'fixture-user','fixture-payload'), [['submit',['review','fixture-user','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0155:2', fn($mock) => process_review_155($mock,'fixture-user','fixture-payload'), [['submit',['review','fixture-user','fixture-payload']]], 'fixture-alternate', null, false, 'alternate');
