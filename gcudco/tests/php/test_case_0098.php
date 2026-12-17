<?php
checkCase('case_0098:1', fn($mock) => process_feedback_98($mock,'fixture-user','fixture-payload'), [['submit',['feedback','fixture-user','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0098:2', fn($mock) => process_feedback_98($mock,'fixture-user','fixture-payload'), [['submit',['feedback','fixture-user','fixture-payload']]], 'fixture-alternate', null, false, 'alternate');
