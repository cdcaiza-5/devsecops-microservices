<?php
checkCase('case_0643:1', fn($mock) => process_archive_643($mock,'fixture-artifact','fixture-digest'), [['stage',['archive','fixture-artifact']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0643:2', fn($mock) => process_archive_643($mock,'fixture-artifact','invalid-fixture'), [['stage',['archive','fixture-artifact']]], 'fixture-ok', null, false, 'normal');
