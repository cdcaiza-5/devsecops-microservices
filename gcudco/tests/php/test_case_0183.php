<?php
checkCase('case_0183:1', fn($mock) => process_filter_183('fixture-value'), [], '<input value=\'fixture-value\'>', null, false, 'normal');
checkCase('case_0183:2', fn($mock) => process_filter_183('fixture\'quote'), [], '<input value=\'fixture\'quote\'>', null, false, 'normal');
