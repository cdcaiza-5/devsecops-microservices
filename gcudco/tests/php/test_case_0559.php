<?php
checkCase('case_0559:1', fn($mock) => process_library_559($mock,'fixture-report'), [['publish',['library']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0559:2', fn($mock) => process_library_559($mock,'failed-fixture'), [['publish',['library']]], 'fixture-ok', null, false, 'normal');
