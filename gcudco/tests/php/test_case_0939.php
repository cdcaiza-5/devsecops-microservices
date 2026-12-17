<?php
checkCase('case_0939:1', fn($mock) => process_feed_939($mock,'fixture-payload'), [['parse',['fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0939:2', fn($mock) => process_feed_939($mock,'xxxxxxxxxxxx'), [['parse',['xxxxxxxxxxxx']]], 'fixture-ok', null, false, 'normal');
