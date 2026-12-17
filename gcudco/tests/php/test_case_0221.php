<?php
checkCase('case_0221:1', fn($mock) => process_description_221('fixture-value'), [], '<p>fixture-value</p>', null, false, 'normal');
checkCase('case_0221:2', fn($mock) => process_description_221('<fixture>'), [], '<p><fixture></p>', null, false, 'normal');
