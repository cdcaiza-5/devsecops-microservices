"""Pruebas de los scripts de ci/ que usa el pipeline.

    python3 -m unittest discover -s ci/tests
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_branch_protection as protection
import validate_branches as branches


class BranchPolicyTests(unittest.TestCase):
    def test_allowed_flow(self):
        for source, target in (("feature/login", "dev"), ("dev", "test"), ("test", "main")):
            self.assertIsNone(branches.rejection(source, target), (source, target))

    def test_blocked_flow(self):
        for source, target in (
            ("feature/login", "test"),  # E03
            ("feature/login", "main"),  # E04
            ("dev", "main"),  # E05
            ("main", "dev"),
            ("test", "dev"),
            ("hotfix/x", "dev"),
            ("feature/", "dev"),
            ("featurex", "dev"),
            ("dev", "release"),
        ):
            self.assertIsNotNone(branches.rejection(source, target), (source, target))

    def test_fork_is_rejected_even_with_valid_names(self):
        self.assertIsNotNone(branches.rejection("dev", "test", same_repository=False))

    def test_cli_exit_codes(self):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(branches.main(["feature/a", "dev"]), 0)
            self.assertEqual(branches.main(["dev", "main"]), 1)
            self.assertEqual(
                branches.main(["dev", "test", "--head-repo", "x/fork", "--base-repo", "o/r"]), 1
            )


def protected(branch, code_owners=True, integration_id=protection.GITHUB_ACTIONS_APP_ID):
    checks = [
        {"context": name, "integration_id": integration_id}
        for name in protection.REQUIRED_CHECKS[branch]
    ]
    return [
        {"type": "deletion"},
        {"type": "non_fast_forward"},
        {"type": "pull_request", "parameters": {"require_code_owner_review": code_owners}},
        {"type": "required_status_checks", "parameters": {"required_status_checks": checks}},
    ]


class FinalSecurityTests(unittest.TestCase):
    def test_fully_protected_branches_pass(self):
        for branch in protection.REQUIRED_CHECKS:
            self.assertEqual(protection.rule_problems(branch, protected(branch)), [])

    def test_missing_rules_and_checks_fail(self):
        rules = [rule for rule in protected("main") if rule["type"] != "non_fast_forward"]
        rules[-1]["parameters"]["required_status_checks"] = [
            check
            for check in rules[-1]["parameters"]["required_status_checks"]
            if check["context"] != "final-security"
        ]
        problems = protection.rule_problems("main", rules)
        self.assertTrue(any("non_fast_forward" in problem for problem in problems))
        self.assertTrue(any("final-security" in problem for problem in problems))

    def test_dev_checks_do_not_satisfy_test(self):
        problems = protection.rule_problems("test", protected("dev"))
        self.assertEqual(len(problems), 3)

    def test_code_owners_and_actions_binding_are_required(self):
        self.assertTrue(protection.rule_problems("dev", protected("dev", code_owners=False)))
        self.assertTrue(protection.rule_problems("dev", protected("dev", integration_id=None)))

    def test_bypass_actors(self):
        self.assertEqual(protection.bypass_problems({"name": "r", "bypass_actors": []}), [])
        self.assertEqual(protection.bypass_problems({"name": "r"}), [])
        self.assertTrue(
            protection.bypass_problems({"name": "r", "bypass_actors": [{"actor_id": 5}]})
        )


if __name__ == "__main__":
    unittest.main()
