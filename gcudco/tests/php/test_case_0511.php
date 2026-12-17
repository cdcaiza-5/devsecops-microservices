<?php
checkCase('case_0511:1', fn($mock) => process_comment_511('fixture-value'), [], '<p>fixture-value</p>', null, false, 'normal');
checkCase('case_0511:2', fn($mock) => process_comment_511('<fixture>'), [], '<p><fixture></p>', null, false, 'normal');
