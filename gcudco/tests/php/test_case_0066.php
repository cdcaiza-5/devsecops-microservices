<?php
checkCase('case_0066:1', fn($mock) => process_member_66('fixture-password'), [], 'c8bb92c7cea0c507b569cf2ddc73896c', null, false, 'normal');
checkCase('case_0066:2', fn($mock) => process_member_66('another-fixture'), [], 'a1c0488098826fcf5081751093c76217', null, false, 'normal');
