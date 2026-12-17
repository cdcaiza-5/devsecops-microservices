<?php
checkCase('case_0847:1', fn($mock) => process_message_847($mock,'fixture-id'), [['get',['message','fixture-id']]], 10, null, false, 'normal');
checkCase('case_0847:2', fn($mock) => process_message_847($mock,'fixture-id'), [['get',['message','fixture-id']]], 0, null, false, 'null');
