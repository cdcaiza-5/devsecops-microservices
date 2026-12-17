<?php
checkCase('case_0276:1', fn($mock) => process_search_276('fixture-value'), [], '<input value=\'fixture-value\'>', null, false, 'normal');
checkCase('case_0276:2', fn($mock) => process_search_276('fixture\'quote'), [], '<input value=\'fixture\'quote\'>', null, false, 'normal');
