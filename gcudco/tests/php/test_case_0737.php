<?php
checkCase('case_0737:1', fn($mock) => process_comment_737($mock,'fixture-id'), [['get',['comment','fixture-id']]], 10, null, false, 'normal');
checkCase('case_0737:2', fn($mock) => process_comment_737($mock,'fixture-id'), [['get',['comment','fixture-id']]], 0, null, false, 'null');
